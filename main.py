from diagnosis_data import questions, jobs, results


def main():
    scores = {
        "勇者": 0,
        "魔法使い": 0,
        "僧侶": 0,
        "盗賊": 0
    }

    print("=== RPG職業診断 ===")

    for i, question in enumerate(questions, 1):
        print(f"\nQ{i}. {question['question']}")

        for j, choice in enumerate(question["choices"], 1):
            print(f"{j}. {choice}")

        while True:
            answer = input("回答を入力してください：")

            if answer in ["1", "2", "3", "4"]:
                answer = int(answer)
                break

            print("1〜4の数字を入力してください。")

        job = jobs[answer - 1]
        scores[job] += 1

    max_score = max(scores.values())

    print("\n=== 診断結果 ===")

    for job, score in scores.items():
        if score == max_score:
            print(f"あなたは{job}タイプです！")
            print(results[job])

    print("\n=== 各職業のポイント ===")

    for job, score in scores.items():
        print(f"{job}：{score}点")


if __name__ == "__main__":
    main()