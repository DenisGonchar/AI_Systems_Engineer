from asteval import Interpreter
import ast
class FormulaEngine:
    def __init__(self):
        self.asteval = Interpreter()

    def extract_variables(self, expression: str) -> set[str]:
        tree = ast.parse(expression, mode='eval')
        return {
            node.id
            for node in ast.walk(tree)
            if isinstance(node, ast.Name)
        }         
        
        
    def calculate(self, expression: str, variables: dict) -> float:
        """
        expression: строка формулы из БД
        variables: словарь параметров
        """
        
        self.asteval.symtable.clear()  # Очистка предыдущих переменных
        
        # Загрузка новых переменных в интерпретатор
        for key, value in variables.items():
            self.asteval.symtable[key] = value
            
        result = self.asteval(expression)
        
        if self.asteval.error:
            raise ValueError('Oшибка в формуле: ' + str(self.asteval.error))
        
        return result