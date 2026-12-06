"""Bayesian Scorer: Calculates disease probabilities using log-odds."""

from medagents.scoring.odds import (
    probability_to_odds, odds_to_log_odds, 
    log_odds_to_odds, odds_to_probability
)


class BayesianScorer:
    """Updates disease probability based on verified evidence."""
    
    def calculate_posterior(self, prior_probability: float, likelihood_ratios: list[float]) -> float:
        """Calculate the final probability after applying all LRs.
        
        Args:
            prior_probability: The initial chance (e.g., 0.20 for 20%)
            likelihood_ratios: A list of LRs from verified evidence
            
        Returns:
            The posterior probability (0 to 1)
        """
        # 1. Convert prior probability to log-odds
        prior_odds = probability_to_odds(prior_probability)
        current_log_odds = odds_to_log_odds(prior_odds)
        
        # 2. Add the log of each Likelihood Ratio
        # In log-space, multiplication becomes addition!
        for lr in likelihood_ratios:
            if lr <= 0:
                continue  # Skip invalid LRs
            current_log_odds += odds_to_log_odds(lr)
            
        # 3. Convert back to probability
        final_odds = log_odds_to_odds(current_log_odds)
        final_probability = odds_to_probability(final_odds)
        
        return final_probability
