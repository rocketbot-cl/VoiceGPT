# coding: utf-8
"""
Base para desarrollo de modulos externos.
Para obtener el modulo/Funcion que se esta llamando:
     GetParams("module")

Para obtener las variables enviadas desde formulario/comando Rocketbot:
    var = GetParams(variable)
    Las "variable" se define en forms del archivo package.json

Para modificar la variable de Rocketbot:
    SetVar(Variable_Rocketbot, "dato")

Para obtener una variable de Rocketbot:
    var = GetVar(Variable_Rocketbot)

Para obtener la Opcion seleccionada:
    opcion = GetParams("option")


Para instalar librerias se debe ingresar por terminal a la carpeta "libs"
    
    pip install <package> -t .

"""

import os
import sys
import requests

base_path = tmp_global_obj["basepath"]
cur_path = base_path + 'modules' + os.sep + 'VoiceGPT' + os.sep + 'libs' + os.sep
if cur_path not in sys.path:
    sys.path.append(cur_path)

global mod_voice_session

GetParams = GetParams # type: ignore
SetVar = SetVar # type: ignore
PrintException = PrintException # type: ignore

try:
    if not mod_air_session : #type:ignore
        mod_air_session = {}
except NameError:
    mod_air_session = {}


module = GetParams("module")

DEFAULT_CONNECT_TIMEOUT = 30   # seconds to establish the connection
DEFAULT_READ_TIMEOUT = 300     # seconds to wait for POST response

def request(method, url, timeout, **kwargs):
    try:
        return requests.request(method, url, timeout=timeout, **kwargs)
    except requests.exceptions.ConnectTimeout:
        raise Exception(f"Could not connect to VoiceGPT within {timeout[0]:g} seconds.")
    except requests.exceptions.ReadTimeout:
        raise Exception(f"VoiceGPT did not respond within {timeout[1]:g} seconds.")
    except requests.exceptions.ConnectionError as e:
        raise Exception(f"Connection error with VoiceGPT: {e}")

def to_seconds(timeout_value, default):
    timeout = default
    if timeout_value not in (None, ""):
        try:
            timeout = float(timeout_value)
        except ValueError:
            raise Exception("The timeout must be a number in seconds")
        if timeout_value <= 0:
            raise Exception("The Timeout must be greater than 0")

    return timeout

try:
    if module == "get_analysis":
        template = GetParams("template")
        files = GetParams("files")
        api_key = GetParams("api_key")
        result = GetParams("result")
        connect_timeout = GetParams("connect_timeout") or ""
        read_timeout = GetParams("read_timeout") or ""
        
        try:
            timeout = (to_seconds(connect_timeout, DEFAULT_CONNECT_TIMEOUT), to_seconds(read_timeout, DEFAULT_READ_TIMEOUT))
            url = "https://api-voicegpt.rocketbot.com/api/sounds/getAnalysis"

            payload = {'template': template}
            files=[('file',(files, open(files,'rb'), 'audio/mpeg'))]

            headers = {'x-api-key': api_key}

            response = request(method="POST", url=url, timeout=timeout, headers=headers, data=payload, files=files)
            res = response.json()['data']
            
            SetVar(result, res)

        except Exception as e:
            SetVar(result, False)
            import traceback
            traceback.print_exc
            PrintException()
            raise e
        
    if module == "get_data":
        file = GetParams("file")
        result = GetParams("result")
        try:
            from tinytag import TinyTag
            tag = TinyTag.get(file)
            SetVar(result, tag)

        except Exception as e:
            SetVar(result, False)
            import traceback
            traceback.print_exc
            PrintException()
            raise e
        
except Exception as e:
            import traceback
            traceback.print_exc
            PrintException()
            raise e