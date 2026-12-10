import sys
from modules.name import name_search 

if sys.argv[1] == "--help":
    print("Привет! Это OSINT инструмент, работает только по открытым источникам. Не нужен никакой API.\n\n`И помни, лучшей разведки никто не произведёт, чем сам человек!` -- моя цитата. Программа лишь автоматизирует некоторые действия\n=> Давай познакомлю тебя со списком комманд:\n- main.py --name <string> --timeout <value> (ищет по никнейму на множестве сайтов, с указанным таймаутом).")

if sys.argv[1] == "--name":
    name = sys.argv[2]
    if sys.argv[3] == "--timeout":
        timeout = float(sys.argv[sys.argv.index("--timeout") + 1])
        name_search(name, timeout)

"""обьяснение:

timeout = float(   sys.argv[   sys.argv.index("--timeout") + 1   ]   )
#          ↑        ↑         ↑                              ↑    ↑
#          |        |         |                              |    |
#          |        |         |                              |    └─ закрываем внутренний []
#          |        |         |                              └────── +1 к индексу
#          |        |         └─ индекс флага "--timeout" в списке
#          |        └─ берём элемент списка по индексу
#          └─ превращаем строку в число



"""