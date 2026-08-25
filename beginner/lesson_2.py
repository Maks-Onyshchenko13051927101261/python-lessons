from typing import Callable, List, Tuple

# def notebook() -> Tuple[Callable[[str], None], Callable[[], List[str]]]:
#    todo_list: List[str] = []
#
#    def add_todo(todo: str) -> None:
#        todo_list.append(todo)
#
#    def get_all() -> List[str]:
#        return todo_list.copy()
#
#    return add_todo, get_all
# add_task, show_tasks = notebook()
# add_task("Купити молоко")
# add_task("Вивчити декоратори в Python")
# print(show_tasks())


# def expanded_form(num: int) -> str:
#   num_str: str = str(num)
#    length: int = len(num_str)
#    parts: list[str] = []
#
#    for index, digit in enumerate(num_str):
#       if digit != "0":
#           zeros_count: int = length - index - 1
#           parts.append(digit + "0" * zeros_count)
#
#    return " + ".join(parts)
# print(expanded_form(12))
# print(expanded_form(42))
# print(expanded_form(70304))

# from functools import wraps
# from typing import Callable, Any, TypeVar
# F = TypeVar("F", bound=Callable[..., Any])
# def count_calls(func: F) -> F:
#    count: int = 0
#    @wraps(func)
#    def wrapper(*args: Any, **kwargs: Any) -> Any:
#        nonlocal count
#        count += 1
#        result = func(*args, **kwargs)
#        print(f"Функцію '{func.__name__}' було викликано {count} раз(ів).")
#        return result
#    return wrapper
# @count_calls
# def say_hello(name: str) -> None:
#    print(f"Привіт, {name}!")
# @count_calls
# def add_numbers(a: int, b: int) -> int:
#    return a + b
# say_hello("Макс")
# say_hello("Олег")
# add_numbers(5, 10)
