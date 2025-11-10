"""
モデル使用コストの計算ツール
"""

def calculate_cost(model: str, tokens_used: int) -> float:
    """
    モデルの使用コストを計算
    
    Args:
        model: モデル名
        tokens_used: 使用したトークン数
    
    Returns:
        コスト（ドル）
    """
    pricing = {
        'gpt-4': 0.03,  # per 1K tokens
        'gpt-3.5': 0.002,
        'claude': 0.01,
        'custom': 0.015  # 例
    }
    
    cost_per_token = pricing.get(model.lower(), 0.01) / 1000
    return tokens_used * cost_per_token


def compare_models(tokens_used: int) -> dict:
    """
    複数のモデルのコストを比較
    
    Args:
        tokens_used: 使用したトークン数
    
    Returns:
        各モデルのコスト
    """
    models = ['gpt-4', 'gpt-3.5', 'claude', 'custom']
    costs = {}
    
    for model in models:
        costs[model] = calculate_cost(model, tokens_used)
    
    return costs


if __name__ == "__main__":
    # サンプル計算
    tokens = 10000
    print(f"\n{tokens} トークン使用時のコスト比較:\n")
    
    costs = compare_models(tokens)
    for model, cost in costs.items():
        print(f"{model:12s}: ${cost:.4f}")
    
    print(f"\n月間コスト見積もり (100万トークン/月):\n")
    monthly_tokens = 1000000
    monthly_costs = compare_models(monthly_tokens)
    for model, cost in monthly_costs.items():
        print(f"{model:12s}: ${cost:.2f}")
