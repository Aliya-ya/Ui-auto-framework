import subprocess
import sys
import os


def run_tests():
    """运行测试并生成 Allure 结果文件"""
    allure_results_dir = "./allure-results"
    os.makedirs(allure_results_dir, exist_ok=True)

    result = subprocess.run([
        "pytest",
        "tests/",
        "-v",
        "--headed",
        "--alluredir", allure_results_dir,  # 这会生成结果文件
    ], capture_output=True, text=True)

    print(result.stdout)
    if result.stderr:
        print("Errors:", result.stderr)

    print(f"测试完成！Allure 结果文件已生成到: {allure_results_dir}")
    print("要查看报告，请安装 Allure 命令行工具")

    return result.returncode


if __name__ == "__main__":
    sys.exit(run_tests())