import dspy
from app.services.evaluators.signatures.salesEvaluationSignature import SalesEvaluationSignature

class SalesEvaluator(dspy.Module):
    def __init__(self):
        super().__init__()
        # We wrap our signature in a predictor. 
        # ChainOfThought forces the LLM to think step-by-step before outputting the final scores,
        # which drastically improves the quality of the evaluation.
        self.prog = dspy.ChainOfThought(SalesEvaluationSignature)
        
    def forward(self, conversation: str):
        # The forward pass simply calls the predictor with the input fields defined in the signature
        result = self.prog(conversation=conversation)
        return result
