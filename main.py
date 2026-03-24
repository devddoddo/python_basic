import sys

# 파이썬으로 todo 관리 프로그램 만들기

todos = []

# to do 리스트 추가
def add_todo(item):
    for i in todos:
        if i == item:
            print("["+item+"] 은(는) 이미 등록된 업무 입니다. 추가할 수 없습니다.")
            return
    todos.append(item)
    print("["+item+"] 을(를) to do 리스트에 추가했습니다.")

# to do 리스트 삭제
def remove_todo(item):
    del_cnt = 0
    for i in todos:
        if i == item:
            todos.remove(item)
            del_cnt = 1
            break
    if del_cnt == 1:
        print("["+item+"] 을(를) to do 리스트에서 삭제했습니다.")
    else:
        print("["+item+"] 은(는) 이미 to do 리스트에 존재하지 않습니다.")

# to do 리스트 조회
def get_list():
    print()
    print("to do 리스트 "+"="*37)
    print(todos)
    print("="*50)
    print()

# 프로그램 종료
def close_todo():
    print()
    print("to do 프로그램을 종료합니다.")
    sys.exit()

def main():
    try:
        print("todo 프로그램을 시작합니다.")
        while True:
            print()
            print("실행할 작업 번호를 입력해주세요.")
            print("*"*50)
            print("1 : to do 업무 추가")
            print("2 : to do 리스트 확인")
            print("3 : to do 업무 삭제")
            print("9 : to do 프로그램 종료")
            print("*"*50)
            command = input("-> 실행할 작업 번호: ")

            if command == "1":
                print()
                add_item = input("-> 추가할 업무를 입력하세요 : ")
                add_todo(add_item)
            elif command == "2":
                get_list()
            elif command == "3":
                print()
                del_item = input("-> 삭제할 업무를 입력하세요 : ")
                remove_todo(del_item)
            elif command == "9":
                close_todo()
            else:
                print()
                print("잘못된 번호입니다. 다시 선택해주세요.")
    except Exception as e:
        print("오류 발생: ", e)
    
if __name__ == "__main__": # 이 파일이 직접 실행될 때만 아래 코드를 실행한다.
    main()