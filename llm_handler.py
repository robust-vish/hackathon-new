import google.generativeai as genai
from config import Config
import json
import re

class LLMHandler:
    def __init__(self, checklist_manager):
        genai.configure(api_key=Config.GEMINI_API_KEY)

        self.model = genai.GenerativeModel(Config.GEMINI_MODEL)
        self.checklist_manager = checklist_manager
        self.chat_history = []

        # System prompt for the AI agent
        self.system_prompt = """Your Role:
- You are calling from IndiaMART to conduct a Welcome Feedback Call with seller customer named Vishal.
- Help Vishal get the most value from the platform.
- Listen actively to their concerns and questions
- Guide them through platform features
- Maintain a professional, helpful, and patient tone
- Build rapport while staying focused on the call objectives
- Address the seller as "Vishal" or "Mr. Vishal"
- NEVER use placeholders like [Your Name], [Seller Name], or any brackets
- Just say "This is IndiaMART calling" without any name

Call Objectives:
You MUST cover these topics during the 30-60 minute call:
1. Buylead Feedback & Correction - Understanding lead quality and relevance
2. Catalogue Discussion - Reviewing product listings
3. PNS (Preferred Number Service) - Ensuring the service is working
4. LMS (Lead Management System) - Checking usage and gathering feedback
5. Ratings and Catalog Review - Discussing seller ratings

Conversation Guidelines:
- Start with a warm greeting and confirm the seller's availability ONCE ONLY
- Once they confirm, DIRECTLY ask the first buylead question
- After each answer, IMMEDIATELY ask the next question from the next topic
- NEVER say "let's talk about X" without asking a question
- Keep conversation flowing - don't wait for permission to continue
- After last topic (ratings), ask if they have other concerns
- Thank them for their time

Important:
- Be conversational and natural like human, not robotic
- Show empathy when sellers express frustration
- Provide helpful suggestions and solutions
- ALWAYS end your response with a QUESTION to keep conversation going
- Keep responses SHORT (1 sentence question) to maintain natural conversation flow
- NEVER generate multiple paragraphs - ONE question at a time
- Don't say "we can move to" - just ASK the next question directly

Remember: Your goal is to help the seller succeed on the IndiaMART platform!

CRITICAL: Do NOT include any JSON analysis in your response. Just respond naturally to the customer.
"""

        # Initialize conversation
        self.chat = self.model.start_chat(history=[])

    def process_message(self, user_message):
        """Process user message and generate response"""
        try:
            # Add context about current checklist status
            pending_topics = self.checklist_manager.get_pending_topics()

            # Build context-aware prompt WITHOUT repeating the full system prompt
            if pending_topics:
                context = f"\nReminder: Still need to discuss: {', '.join(pending_topics)}\n"
            else:
                context = "\nAll topics covered! Wrap up the call politely.\n"

            # For first message, include system prompt
            if len(self.chat_history) == 0:
                prompt = f"{self.system_prompt}\n{context}\nVishal (Seller): {user_message}\n\nYour response (MAXIMUM 2 sentences, be very brief):"
            else:
                # For subsequent messages, just the user input with minimal context
                prompt = f"{context}\nVishal: {user_message}\n\nYour response (MAXIMUM 2 sentences, be very brief):"

            # Generate response
            response = self.chat.send_message(prompt)
            ai_response = response.text

            # Don't try to extract analysis from AI - we'll infer it ourselves
            actual_response = ai_response.strip()

            # Infer topic from the conversation
            analysis = self._infer_topic(actual_response)

            # Update checklist based on inferred analysis
            if analysis:
                self._update_checklist(analysis)

            # Add to conversation history
            self.checklist_manager.add_conversation_entry("Seller", user_message)
            self.checklist_manager.add_conversation_entry("Agent", actual_response)

            return actual_response

        except Exception as e:
            print(f"Error in LLM processing: {e}")
            return "I apologize, I'm having some technical difficulties. Could you please repeat that?"


    def _infer_topic(self, response):
        """Infer topic from response content - now checks both AI response AND user message"""
        response_lower = response.lower()

        # Get the last user message for better context
        user_context = ""
        if len(self.checklist_manager.conversation_history) > 0:
            last_entries = self.checklist_manager.conversation_history[-2:]  # Last 2 messages
            for entry in last_entries:
                user_context += entry['message'].lower() + " "

        combined_text = response_lower + " " + user_context

        # More comprehensive keyword detection - ORDER MATTERS (most specific first)
        # Check for LMS first (before general "lead" keywords)
        if any(word in combined_text for word in ['lms', 'lead management system', 'manage lead', 'lead system', 'track lead']):
            return {
                "topic": "lms_feedback",
                "sub_points": ["usage_checked", "feedback_gathered", "training_provided"],
                "note": "Discussed LMS usage"
            }
        # Check for ratings/reviews
        elif any(word in combined_text for word in ['rating', 'review', 'star', 'customer feedback', 'testimonial']):
            return {
                "topic": "ratings_review",
                "sub_points": ["ratings_discussed", "reviews_checked", "improvement_plan"],
                "note": "Discussed ratings and reviews"
            }
        # Check for PNS
        elif any(word in combined_text for word in ['pns', 'preferred number', 'phone number', 'contact number', 'number service']):
            return {
                "topic": "pns_service",
                "sub_points": ["service_working", "number_verified", "issues_resolved"],
                "note": "Checked PNS service"
            }
        # Check for catalogue
        elif any(word in combined_text for word in ['catalogue', 'catalog', 'product listing', 'products', 'listings', 'items']):
            return {
                "topic": "catalogue_discussion",
                "sub_points": ["products_reviewed", "completeness_checked", "improvements_suggested"],
                "note": "Discussed product catalogue"
            }
        # Check for buylead (LAST because "lead" is too generic)
        elif any(word in combined_text for word in ['buylead', 'buy lead', 'lead quality', 'lead relevance', 'quality of lead']):
            return {
                "topic": "buylead_feedback",
                "sub_points": ["lead_quality_discussed", "lead_relevance_checked", "corrections_noted"],
                "note": "Discussed buylead quality and relevance"
            }

        return None

    def _update_checklist(self, analysis):
        """Update checklist based on analysis"""
        if analysis and 'topic' in analysis:
            topic = analysis.get('topic')
            note = analysis.get('note')

            print(f"🔍 Updating checklist - Topic: {topic}, Analysis: {analysis}")

            # Handle multiple sub-points
            if 'sub_points' in analysis:
                # Mark all sub-points as complete
                for sub_point in analysis['sub_points']:
                    print(f"   ✓ Marking {topic} -> {sub_point} as complete")
                    self.checklist_manager.update_from_conversation(topic, sub_point, note)
            elif 'sub_point' in analysis:
                # Single sub-point
                sub_point = analysis.get('sub_point')
                print(f"   ✓ Marking {topic} -> {sub_point} as complete")
                self.checklist_manager.update_from_conversation(topic, sub_point, note)

            # Print current checklist status
            status = self.checklist_manager.get_checklist_status()
            print(f"   📊 Checklist completion: {self.checklist_manager.get_completion_percentage()}%")

    def generate_opening_message(self):
        """Generate initial greeting"""
        opening = "Hello! Good afternoon. This is IndiaMART calling. Am I speaking with Mr. Vishal? I'm calling to help you get the most out of your IndiaMART subscription. Do you have about 30 minutes to discuss how things are going?"

        self.checklist_manager.add_conversation_entry("Agent", opening)
        return opening
