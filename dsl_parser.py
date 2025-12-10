def dsl_to_python():
    return "(df['close'] > df['close'].rolling(20).mean()) & (df['volume'] > 1000000)"
