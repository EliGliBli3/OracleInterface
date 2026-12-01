import os
import sys
from collections.abc import Callable

from logger import *
lazy import Engines.oracle_engine as fscm
from main import DEV_MODE


class Button:
    def __init__(self, name: str, action: Callable):
        self.name = name
        self.action = action

class Page:
    def __init__(self, name: str, _context: list):
        self.name = name
        self.context = _context

class ButtonPage(Page):
    def __init__(self, name: str, buttons: list[Button], _context: list):
        super().__init__(name, _context)
        self.buttons = buttons

class InputPage(Page):
    def __init__(self, name: str, msg: str, action: Callable, _context: list):
        super().__init__(name, _context)
        self.msg = msg
        self.action: Callable = action

curr_page: Page

def go_to_page(page: ButtonPage | InputPage, _context: list[str] | None = None):
    global curr_page

    os.system('cls')
    curr_page = page

    print(f"----- {page.name} -----\n")
    if isinstance(page, ButtonPage):
        for i, button in enumerate(page.buttons):
            print(f"({i}) {button.name}")
        try:
            selection = int(input("Select an action > "))

            button: Button = page.buttons[selection]
            button.action(page.context)
        except Exception as e:
            log(e, LogLevel.WARN)
            go_to_page(page)
    elif isinstance(page, InputPage):
        try:
            _input = input(page.msg + " > ")

            ctx: list = [x for x in page.context]
            ctx.append(_input)

            page.action(ctx)
        except Exception as e:
            log(e, LogLevel.WARN)
            go_to_page(page)


class Pages:
    def __init__(self):
        self.home = None
        self.get_wo = None
        self.mass_disposition_ncs = None
        self.mass_disposition_disposition = None

        self.set_pages()

    def set_pages(self):
        self.home = ButtonPage(
            "Home",
            [
                Button(
                    "Get Work Order Details",
                    lambda args: go_to_page(self.get_wo)
                ),
                Button(
                    "Approve All Pending Quality Issues",
                    lambda args: fscm.approve_all_pending_issues()
                ),
                Button(
                    "Mass Disposition and Set Approval",
                    lambda args: go_to_page(self.mass_disposition_ncs)
                )
            ]
            + ([
                Button(
                    "Test Function",
                    lambda args: fscm.test_func()
                ),
            ] if DEV_MODE else [])
            + [
                Button(
                    "Exit",
                    sys.exit
                ),
            ],
            _context = []
        )

        self.get_wo = InputPage(
            "Get Work Order Details",
            "Enter Work Order Number",
            Pages.page_get_wo_action,
            _context = []
        )

        self.mass_disposition_ncs = InputPage(
            "Mass Disposition and Set Approval",
            "Enter comma-separated list of NC numbers (JUST THE NUMBER, NO 'NC' OR OTHER CHARACTERS)",
            lambda args: go_to_page(self.mass_disposition_disposition, args[0]),
            _context= []
        )
        self.mass_disposition_disposition = lambda _context: ButtonPage(
            "Choose a Disposition",
            {
                Button(
                    "Rework to Specification",
                    lambda args: fscm.mass_disposition_and_set_approval(_context.strip().split(','), )
                )
            }
        )

    def page_get_wo_action(_input: str):
        log("This feature is currently under development. Sorry!")

        foo: str = ""
        foo.strip().split(',')

        return

        log(f"Fetching WO-SAU-{_input[0]}")
        wo: fscm.WorkOrder = fscm.get_work_order(_input[0])

        log(f"Found WO-SAU-{_input[0]} ({wo.status})")
        go_to_page(InputPage(
            name=f"WO-SAU-{_input[0]}",
            msg=f"Type: {wo.type} ({wo.status})\n"
                f"Item: {wo.item} (QTY: {wo.quantity})\n"
                f"Description: {wo.description}\n"
                f"Timespan: {wo.start_date} -> {wo.completion_date}"
                + "\n\n",
            action=lambda args: go_to_page(get_home_page()),
            _context=[]
        ))


pages: Pages = Pages()
def get_home_page():
    return pages.home