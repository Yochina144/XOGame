from game import XOGame

def test_multiple_games():
    results = {'X': 0, 'O': 0, 'tie': 0}
    
    for i in range(100):
        game = XOGame()
        winner = game.run_game()
        if winner:
            results[winner] += 1
        else:
            results['tie'] += 1
    
    print("Results of 100 games:")
    print(f"X wins: {results['X']}")
    print(f"O wins: {results['O']}")
    print(f"Ties: {results['tie']}")

test_multiple_games()