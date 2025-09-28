import random

def guess_game():
    target = random.randint(1, 100)
    attempts = 0
    high_scores = []  # 模拟高分榜
    
    while True:
        try:
            guess = int(input("猜数字 (1-100): "))
            attempts += 1
            if guess < target:
                print("太小了！")
            elif guess > target:
                print("太大了！")
            else:
                print(f"恭喜！用了{attempts}次猜中。")
                high_scores.append(attempts)
                high_scores.sort()
                print("高分榜:", high_scores[:3])
                break
        except ValueError:
            print("请输入整数")

guess_game()
