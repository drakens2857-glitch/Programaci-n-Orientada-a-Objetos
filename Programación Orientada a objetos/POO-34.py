import logging
import functools
import json
import time
from datetime import datetime

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)

def detailed_logger(include_args=True, include_result=True):
    def decorator(func):
        logger = logging.getLogger(func.__qualname__)
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            call_info = {
                'function': func.__qualname__,
                'timestamp': datetime.now().isoformat(),
                'call_id': id(args) if args else id(kwargs)
            }
            if include_args:
                try:
                    call_info['args'] = [str(arg) for arg in args[1:]]
                    call_info['kwargs'] = {k: str(v) for k, v in kwargs.items()}
                except:
                    call_info['args'] = ['<no serializable>']
                logger.info(f"ENTRADA: {json.dumps(call_info, indent=2)}")

            try:
                start_time = time.time()
                result = func(*args, **kwargs)
                end_time = time.time()
                exit_info = {
                    'function': func.__qualname__,
                    'call_id': call_info['call_id'],
                    'duration': end_time - start_time,
                    'status': 'success'
                }
                if include_result:
                    try:
                        exit_info['result'] = str(result)
                    except:
                        exit_info['result'] = '<no serializable>'
                    logger.info(f"SALIDA: {json.dumps(exit_info, indent=2)}")
                return result
            except Exception as e:
                error_info = {
                    'function': func.__qualname__,
                    'call_id': call_info['call_id'],
                    'error': str(e),
                    'error_type': type(e).__name__
                }
                logger.error(f"ERROR: {json.dumps(error_info, indent=2)}")
                raise
        return wrapper
    return decorator


class ServicioBanco:
    def __init__(self):
        self.cuentas = {}

    @detailed_logger(include_args=True, include_result=True)
    def crear_cuenta(self, numero, saldo_inicial):
        if numero in self.cuentas:
            raise ValueError(f"Cuenta {numero} ya existe")
        self.cuentas[numero] = saldo_inicial
        return f"Cuenta {numero} creada"

    @detailed_logger()
    def transferir(self, origen, destino, cantidad):
        if origen not in self.cuentas:
            raise ValueError(f"Cuenta origen {origen} no existe")
        if destino not in self.cuentas:
            raise ValueError(f"Cuenta destino {destino} no existe")
        if self.cuentas[origen] < cantidad:
            raise ValueError("Saldo insuficiente")
        self.cuentas[origen] -= cantidad
        self.cuentas[destino] += cantidad
        return f"Transferencia completada: {cantidad}"


banco = ServicioBanco()
banco.crear_cuenta("001", 1000)
banco.crear_cuenta("002", 500)
banco.transferir("001", "002", 200)
