# 🤖 مرحباً من Antigravity AI!
# تم إنشاء هذا الكود تلقائياً بواسطة Antigravity

def greet(name):
    """دالة ترحيب بسيطة"""
    return f"أهلاً وسهلاً، {name}! 🎉"

def fibonacci(n):
    """حساب متتالية فيبوناتشي"""
    if n <= 0:
        return []
    elif n == 1:
        return [0]
    sequence = [0, 1]
    while len(sequence) < n:
        sequence.append(sequence[-1] + sequence[-2])
    return sequence

def is_prime(num):
    """التحقق إذا كان الرقم أولياً"""
    if num < 2:
        return False
    for i in range(2, int(num**0.5) + 1):
        if num % i == 0:
            return False
    return True

if __name__ == "__main__":
    print(greet("Omar Ahmed"))
    print(f"أول 10 أرقام فيبوناتشي: {fibonacci(10)}")
    primes = [n for n in range(2, 50) if is_prime(n)]
    print(f"الأرقام الأولية حتى 50: {primes}")