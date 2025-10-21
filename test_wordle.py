import unittest
from unittest.mock import patch  # Import patch to mock the wordle_reset function
from PLAYER import wordle_reset, guesses_count, current_guess, game_result  # Import variables to test

class TestWordleReset(unittest.TestCase):
    @patch('PLAYER.wordle_reset')  # Mock the wordle_reset function
    def test_wordle_reset_guesses_count(self, mock_wordle_reset):
        # Call the function being tested
        wordle_reset()

        # Assert the expected behavior
        self.assertEqual(guesses_count, 0)

    @patch('PLAYER.wordle_reset')  # Mock the wordle_reset function
    def test_wordle_reset_current_guess(self, mock_wordle_reset):
        # Call the function being tested
        wordle_reset()

        # Assert the expected behavior
        self.assertEqual(current_guess, [])

    @patch('PLAYER.wordle_reset')  # Mock the wordle_reset function
    def test_wordle_reset_game_result(self, mock_wordle_reset):
        # Call the function being tested
        wordle_reset()

        # Assert the expected behavior
        self.assertEqual(game_result, "")

if __name__ == '__main__':
    unittest.main()
