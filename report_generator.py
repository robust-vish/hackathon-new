from datetime import datetime
import json

class ReportGenerator:
    def __init__(self, checklist_manager):
        self.checklist_manager = checklist_manager

    def generate_report(self):
        """Generate comprehensive call report"""
        summary = self.checklist_manager.get_summary()

        completion_percentage = summary['completion_percentage']
        completed_topics = summary['completed_topics']
        pending_topics = summary['pending_topics']
        detailed_status = summary['detailed_status']

        # Calculate quality score (1-5 scale)
        quality_score = self._calculate_quality_score(detailed_status, completion_percentage)

        # Generate missed items list
        missed_items = self._get_missed_items(detailed_status)

        report = {
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "call_duration": self._estimate_duration(),
            "checklist_completion": f"{completion_percentage}%",
            "topics_covered": completed_topics,
            "topics_missed": pending_topics,
            "missed_checklist_items": missed_items,
            "overall_quality_score": f"{quality_score}/5",
            "detailed_breakdown": detailed_status,
            "conversation_length": summary['conversation_length'],
            "recommendations": self._generate_recommendations(pending_topics, missed_items)
        }

        return report

    def _calculate_quality_score(self, detailed_status, completion_percentage):
        """Calculate overall quality score based on completion"""
        # Base score on completion percentage
        base_score = (completion_percentage / 100) * 5

        # Adjust for sub-point completion
        sub_point_scores = []
        for topic in detailed_status.values():
            sub_point_scores.append(topic['completion'])

        avg_sub_completion = sum(sub_point_scores) / len(sub_point_scores) if sub_point_scores else 0
        sub_score = (avg_sub_completion / 100) * 5

        # Weighted average: 70% main topics, 30% sub-points
        final_score = (base_score * 0.7) + (sub_score * 0.3)

        return round(final_score, 1)

    def _get_missed_items(self, detailed_status):
        """Get list of missed checklist items"""
        missed = []

        for key, topic in detailed_status.items():
            if not topic['completed']:
                # Check which sub-points were missed
                for sub_point, completed in topic['sub_points'].items():
                    if not completed:
                        missed.append(f"{topic['name']}: {sub_point.replace('_', ' ').title()}")

        return missed

    def _estimate_duration(self):
        """Estimate call duration based on conversation length"""
        conv_length = self.checklist_manager.conversation_history
        # Rough estimate: each exchange takes about 30 seconds
        estimated_minutes = (len(conv_length) * 0.5)
        return f"{int(estimated_minutes)} minutes"

    def _generate_recommendations(self, pending_topics, missed_items):
        """Generate recommendations for improvement"""
        recommendations = []

        if pending_topics:
            recommendations.append(f"Follow up on these topics: {', '.join(pending_topics)}")

        if len(missed_items) > 5:
            recommendations.append("Consider more structured approach to cover all checklist items")

        if not pending_topics and not missed_items:
            recommendations.append("Excellent call coverage! All topics addressed comprehensively")

        return recommendations

    def generate_html_report(self, report):
        """Generate HTML formatted report"""
        html = f"""
        <html>
        <head>
            <title>IndiaMART Welcome Call Report</title>
            <style>
                body {{ font-family: Arial, sans-serif; padding: 20px; }}
                .header {{ background: #0066cc; color: white; padding: 15px; margin-bottom: 20px; }}
                .metric {{ background: #f0f0f0; padding: 10px; margin: 10px 0; border-radius: 5px; }}
                .success {{ color: green; }}
                .warning {{ color: orange; }}
                .error {{ color: red; }}
                .section {{ margin: 20px 0; }}
                ul {{ list-style-type: none; padding-left: 0; }}
                li {{ padding: 5px 0; }}
            </style>
        </head>
        <body>
            <div class="header">
                <h1>IndiaMART Welcome Feedback Call Report</h1>
                <p>{report['timestamp']}</p>
            </div>

            <div class="section">
                <h2>Call Summary</h2>
                <div class="metric">
                    <strong>Call Duration:</strong> {report['call_duration']}
                </div>
                <div class="metric">
                    <strong>Checklist Completion:</strong>
                    <span class="{'success' if int(report['checklist_completion'].rstrip('%')) >= 80 else 'warning' if int(report['checklist_completion'].rstrip('%')) >= 60 else 'error'}">
                        {report['checklist_completion']}
                    </span>
                </div>
                <div class="metric">
                    <strong>Overall Quality Score:</strong>
                    <span class="{'success' if float(report['overall_quality_score'].split('/')[0]) >= 4 else 'warning' if float(report['overall_quality_score'].split('/')[0]) >= 3 else 'error'}">
                        {report['overall_quality_score']}
                    </span>
                </div>
            </div>

            <div class="section">
                <h2>Topics Covered</h2>
                <ul>
                    {''.join(f'<li class="success">✓ {topic}</li>' for topic in report['topics_covered'])}
                </ul>
            </div>

            <div class="section">
                <h2>Topics Missed</h2>
                <ul>
                    {''.join(f'<li class="error">✗ {topic}</li>' for topic in report['topics_missed']) if report['topics_missed'] else '<li class="success">None - All topics covered!</li>'}
                </ul>
            </div>

            <div class="section">
                <h2>Missed Checklist Items</h2>
                <ul>
                    {''.join(f'<li class="warning">⚠ {item}</li>' for item in report['missed_checklist_items']) if report['missed_checklist_items'] else '<li class="success">None - All items completed!</li>'}
                </ul>
            </div>

            <div class="section">
                <h2>Recommendations</h2>
                <ul>
                    {''.join(f'<li>• {rec}</li>' for rec in report['recommendations'])}
                </ul>
            </div>
        </body>
        </html>
        """
        return html

    def save_report(self, report, filename="call_report"):
        """Save report to JSON file"""
        filepath = f"{filename}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
        with open(filepath, 'w') as f:
            json.dump(report, f, indent=2)
        return filepath
