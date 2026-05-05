import dspy

class SalesEvaluationSignature(dspy.Signature):
    """
    Analyze a sales conversation transcript and evaluate the salesperson's performance.
    Provide quantitative scores and actionable feedback.
    """
    
    conversation = dspy.InputField(desc="The JSON or raw text transcript of the sales conversation")
    
    overall_score = dspy.OutputField(desc="An overall performance score from 0 to 100", type=int)
    coherence = dspy.OutputField(desc="A score from 0.0 to 1.0 evaluating how logically the conversation flowed", type=float)
    relevance = dspy.OutputField(desc="A score from 0.0 to 1.0 evaluating how well the salesperson addressed the customer's specific needs", type=float)
    feedback = dspy.OutputField(desc="A concise 1-2 sentence feedback highlighting the biggest area for improvement")
