



# VoiceGPT
  
Envía un audio y recibe la data según el template creado en VoiceGPT.  

*Read this in other languages: [English](Manual_VoiceGPT.md), [Português](Manual_VoiceGPT.pr.md), [Español](Manual_VoiceGPT.es.md)*
  
![banner](imgs/Banner-VoiceGPT.jpg)
## Como instalar este módulo
  
Para instalar el módulo en Rocketbot Studio, se puede hacer de dos formas:
1. Manual: __Descargar__ el archivo .zip y descomprimirlo en la carpeta modules. El nombre de la carpeta debe ser el mismo al del módulo y dentro debe tener los siguientes archivos y carpetas: \__init__.py, package.json, docs, example y libs. Si tiene abierta la aplicación, refresca el navegador para poder utilizar el nuevo modulo.
2. Automática: Al ingresar a Rocketbot Studio sobre el margen derecho encontrara la sección de **Addons**, seleccionar **Install Mods**, buscar el modulo deseado y presionar install.  


## Descripción de los comandos

### Analizar audio
  
Obtiene de un audio los datos indicados en el template de VoiceGPT
|Parámetros|Descripción|ejemplo|
| --- | --- | --- |
|API Key|Key generada en la sección Perfil de VoiceGPT.|eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.ey...|
|ID del Template|El ID del template a ocupar. Puede sacarse de la url https//voicegpt.rocketbot.com/#/template/{template}|83540b69bb195851896cd3881555c222|
|Seleccione el audio|URL de la ubicación y nombre del audio a enviar|C:/Users/user/Downloads/file.mp3|
|Tiempo para conectar (seg)|Segundos máximos para establecer la conexión con VoiceGPT. Por defecto 30.|30|
|Tiempo máximo de respuesta (seg)|Segundos máximos de espera de la respuesta. Por defecto 300 (5 min). Si se supera, el comando lanza un error.|300|
|Asignar resultado a variable|Variable donde se almacenará el resultado.|Variable|

### Obtener información del audio
  
Obtiene toda la información de un audio, como el artista, la duración, etc.
|Parámetros|Descripción|ejemplo|
| --- | --- | --- |
|Seleccione el audio|URL de la ubicación y nombre del audio a enviar|C:/Users/user/Downloads/file.mp3|
|Asignar resultado a variable|Variable donde se almacenará el resultado.|Variable|
