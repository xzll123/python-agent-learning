def print_file_info(file_name):
    try:
        with open(file_name,"r",encoding="UTF-8") as f:
            content = f.read()
            print("文件内容如下：")
            print(content)

    except FileNotFoundError:
        print(f"文件不存在：{file_name}")
    except UnicodeDecodeError:
        print(f"编码错误：{file_name}")
    except Exception as e:
        print(f"程序异常：{e}")




if __name__ == "__main__":
     print_file_info('D:\workbuddyworkplace\AIAgent 学习\python-agent-learning\day5\practice.txt')
    