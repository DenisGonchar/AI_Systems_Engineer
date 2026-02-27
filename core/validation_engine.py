from utils.logger import Logger

log = Logger()

class ValidationEngine:
    def apply(
        self,
        required_vars: set[str],
        variables: dict,
        required_params: dict | None,
    ) -> dict:
        
        if not required_params:
            return variables
        
        for var in required_vars:
            rules = required_params.get(var)
            if not rules:
                continue
            
            value = variables.get(var)
            
            #Обезательные переменные
            if rules.get('required') and value is None:
                log.error(f'Переменная {var} обязательна для расчета')  
                raise ValueError(f"Переменная {var} обязательна для расчета")
            
            #Default
            if value is None and 'default' in rules:
                variables[var] = rules['default']
                
            #Default from
            if value is None and 'default_from' in rules:
                default_from_var = rules['default_from']
                variables[var] = variables.get(default_from_var)
        
        return variables