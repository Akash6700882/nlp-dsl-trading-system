def dsl_to_python():
    python_expr = "(df['close'] > df['close'].rolling(2).mean()) & (df['volume'] > 1000000)"
    return python_expr
