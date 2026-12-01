from diagnosis_data import questions, jobs, results, job_descriptions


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

    # 最も点数が高い職業を確認する
    top_jobs = []

    for job, score in scores.items():
        if score == max_score:
            top_jobs.append(job)

    # 同点の場合、職業を選択する
    if len(top_jobs) > 1:
        print("\n=== 同点の職業 ===")
        print("複数の職業が同じ点数になりました。")

        for i, job in enumerate(top_jobs, 1):
            print(f"{i}. {job}")

        while True:
            answer = input("選びたい職業の番号を入力してください：")

            if answer.isdigit():
                answer = int(answer)

                if 1 <= answer <= len(top_jobs):
                    selected_job = top_jobs[answer - 1]
                    break

            print("正しい番号を入力してください。")

    else:
        selected_job = top_jobs[0]

    # 診断結果を表示する
    print("\n=== 診断結果 ===")
    print(f"あなたは{selected_job}タイプです！")
    print(results[selected_job])

    # 選ばれた職業の説明を表示する
    print("\n=== あなたの冒険 ===")
    print(job_descriptions[selected_job])

    # 各職業のポイントを表示する
    print("\n=== 各職業のポイント ===")

    for job, score in scores.items():
        print(f"{job}：{score}点")


if __name__ == "__main__":
    main()