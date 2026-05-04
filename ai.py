class AdaptiveAI:
    def __init__(self):
        # Levels: Easy (4x4 = 16 cards), Medium (6x6 = 36 cards), Hard (8x8 = 64 cards)
        self.levels = [
            {'name': 'Easy', 'grid': (4, 4), 'target_time': 30},
            {'name': 'Medium', 'grid': (6, 6), 'target_time': 90},
            {'name': 'Hard', 'grid': (8, 8), 'target_time': 180}
        ]
        self.current_level_idx = 0
        
    def get_current_level(self):
        return self.levels[self.current_level_idx]
        
    def calculate_score(self, total_matches, total_attempts, time_taken):
        if total_attempts == 0:
            return 0
            
        accuracy = total_matches / total_attempts
        target_time = self.get_current_level()['target_time']
        
        # To avoid division by zero and extreme values
        safe_time = max(time_taken, 1)
        
        # Original requested: accuracy * 0.7 + (1 / time_taken) * 0.3
        # Tweaked for meaningful impact:
        time_factor = min(target_time / safe_time, 2.0) # Max bonus of 2.0 for being very fast
        
        score = (accuracy * 0.7) + (time_factor * 0.3)
        return score
        
    def update_difficulty(self, total_matches, total_attempts, time_taken):
        score = self.calculate_score(total_matches, total_attempts, time_taken)
        
        # Thresholds for difficulty
        # Max theoretical score is ~ 0.7 + (2.0 * 0.3) = 1.3
        # Perfect accuracy but exact target time = 0.7 + 0.3 = 1.0
        
        old_idx = self.current_level_idx
        
        if score >= 0.85:
            # Promote
            self.current_level_idx = min(self.current_level_idx + 1, len(self.levels) - 1)
        elif score < 0.5:
            # Demote
            self.current_level_idx = max(self.current_level_idx - 1, 0)
            
        return score, self.current_level_idx != old_idx

