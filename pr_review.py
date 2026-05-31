# AI‑PR‑Review‑Assistant
# AI 代码评审助手 - 控制台极简版

def summarize_pr_diff(diff_text):
    """对PR代码变更进行总结"""
    length = len(diff_text.strip())
    return f"本次PR变更总结：\n- 代码总字符数：{length}\n- 主要为业务逻辑代码修改"

def detect_code_risk(code):
    """检测代码中的风险点"""
    risks = []
    if "print(" in code:
        risks.append("风险点：直接使用print打印日志，建议改用logging模块")
    if "api_key" in code or "token" in code or "pwd" in code or "password" in code:
        risks.append("高危风险：发现硬编码密钥，存在安全泄露隐患")
    if "try" not in code and len(code) > 60:
        risks.append("优化建议：缺少异常捕获逻辑，程序容错性较差")
    return risks

def generate_review_suggestions(code):
    """生成代码评审建议"""
    suggestions = [
        "建议为核心函数添加注释，提高可读性",
        "变量尽量使用语义化命名，避免单字母命名",
        "复杂逻辑可拆分为多个小函数，降低耦合"
    ]
    return suggestions

if __name__ == "__main__":
    print("===== AI PR 代码评审助手 =====")
    pr_content = input("请粘贴需要评审的PR代码内容：\n")

    print("\n【AI 变更总结】")
    print(summarize_pr_diff(pr_content))

    print("\n【风险代码检测】")
    risk_list = detect_code_risk(pr_content)
    for item in risk_list:
        print("-", item)

    print("\n【评审优化建议】")
    sug_list = generate_review_suggestions(pr_content)
    for item in sug_list:
        print("-", item)

# 新增评审日志打印
import time
print(f"AI评审启动时间: {time.strftime('%Y-%m-%d %H:%M:%S')}")