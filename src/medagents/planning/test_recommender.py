"""The Active Planner: Recommends the next best clinical step.

It looks at what symptoms are missing to confirm a disease, and
ranks them by cost (free questions first, expensive lab tests last).
"""

class ActivePlanner:
    
    def recommend_next_steps(self, disease: str, missing_symptoms: list[str]) -> list[dict]:
        """Generate a cost-ranked list of recommendations."""
        
        recommendations = []
        
        for symptom in missing_symptoms:
            # In a real system, this would query a database of test costs.
            # For now, we simulate that physical symptoms are free to ask about,
            # and lab tests cost money.
            if "test" in symptom.lower() or "count" in symptom.lower() or "scan" in symptom.lower():
                cost = 500  # Expensive (e.g., Blood test, X-Ray)
                action = "Order Lab Test"
            else:
                cost = 0    # Free (e.g., "Ask about cough", "Check for rash")
                action = "Ask Patient"
                
            recommendations.append({
                "symptom_to_check": symptom,
                "action": action,
                "estimated_cost_inr": cost
            })
            
        # Sort the list so free actions (cost 0) come first
        recommendations.sort(key=lambda x: x["estimated_cost_inr"])
        
        return recommendations
