class ChecklistManager:
    def __init__(self):
        self.checklist = {
            "buylead_feedback": {
                "name": "Buylead Feedback & Correction",
                "completed": False,
                "sub_points": {
                    "lead_quality_discussed": False,
                    "lead_relevance_checked": False,
                    "corrections_noted": False
                },
                "notes": []
            },
            "catalogue_discussion": {
                "name": "Catalogue Discussion",
                "completed": False,
                "sub_points": {
                    "products_reviewed": False,
                    "completeness_checked": False,
                    "improvements_suggested": False
                },
                "notes": []
            },
            "pns_service": {
                "name": "PNS (Preferred Number Service)",
                "completed": False,
                "sub_points": {
                    "service_working": False,
                    "number_verified": False,
                    "issues_resolved": False
                },
                "notes": []
            },
            "lms_feedback": {
                "name": "LMS (Lead Management System)",
                "completed": False,
                "sub_points": {
                    "usage_checked": False,
                    "feedback_gathered": False,
                    "training_provided": False
                },
                "notes": []
            },
            "ratings_review": {
                "name": "Ratings and Catalog Review",
                "completed": False,
                "sub_points": {
                    "ratings_discussed": False,
                    "reviews_checked": False,
                    "improvement_plan": False
                },
                "notes": []
            }
        }

        self.conversation_history = []
        self.current_topic = None

    def update_from_conversation(self, topic_key, sub_point=None, note=None):
        """Update checklist based on conversation analysis"""
        if topic_key in self.checklist:
            if sub_point and sub_point in self.checklist[topic_key]["sub_points"]:
                print(f"      ✅ ACTUALLY UPDATED: {topic_key}.{sub_point} = True")
                self.checklist[topic_key]["sub_points"][sub_point] = True
            elif sub_point:
                print(f"      ❌ SUB-POINT NOT FOUND: {sub_point} not in {list(self.checklist[topic_key]['sub_points'].keys())}")

            if note:
                self.checklist[topic_key]["notes"].append(note)

            # Auto-complete topic if all sub-points are done
            all_complete = all(self.checklist[topic_key]["sub_points"].values())
            if all_complete:
                self.checklist[topic_key]["completed"] = True
                print(f"      🎉 TOPIC COMPLETED: {topic_key}")

            self.current_topic = topic_key
        else:
            print(f"      ❌ TOPIC NOT FOUND: {topic_key}")

    def mark_topic_complete(self, topic_key):
        """Manually mark a topic as complete"""
        if topic_key in self.checklist:
            self.checklist[topic_key]["completed"] = True

    def get_completion_percentage(self):
        """Calculate overall completion percentage"""
        total_topics = len(self.checklist)
        completed_topics = sum(1 for topic in self.checklist.values() if topic["completed"])
        return int((completed_topics / total_topics) * 100)

    def get_completed_topics(self):
        """Get list of completed topic names"""
        return [topic["name"] for topic in self.checklist.values() if topic["completed"]]

    def get_pending_topics(self):
        """Get list of pending topic names"""
        return [topic["name"] for topic in self.checklist.values() if not topic["completed"]]

    def get_checklist_status(self):
        """Get current status of all checklist items"""
        status = {}
        for key, topic in self.checklist.items():
            status[key] = {
                "name": topic["name"],
                "completed": topic["completed"],
                "sub_points": topic["sub_points"],
                "notes": topic["notes"],
                "completion": sum(topic["sub_points"].values()) / len(topic["sub_points"]) * 100
            }
        return status

    def add_conversation_entry(self, speaker, message):
        """Add entry to conversation history"""
        self.conversation_history.append({
            "speaker": speaker,
            "message": message,
            "topic": self.current_topic
        })

    def get_summary(self):
        """Generate summary for final report"""
        return {
            "completion_percentage": self.get_completion_percentage(),
            "completed_topics": self.get_completed_topics(),
            "pending_topics": self.get_pending_topics(),
            "detailed_status": self.get_checklist_status(),
            "conversation_length": len(self.conversation_history)
        }
