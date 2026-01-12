# Sprint7
Repositorio sprint 7
El proyecto de este sprint aborda la creacion de una api.
Para lograr este objetivo se siguieron los pasos descritos acontinuación:
1.-Se creo un repositorio en git con los archivos readme y gitignore, ambos con plantilla de Python.
2.-Se clono el repositorio con el nombre Sprint7 a VSCode
Nota: Es importante haber instalado git en el ordenador para posteriormente clonar el repositorio, de lo contrario nos enviara error
3.-Se instalaron los paquetes pandas, plotly y stramlit.
Nota: Es importante haber instalado Pyhton, de lo contrario no se podran instaar los paquetes anteriormente mencionados.
Se descargo el archivo vehicles_us.csv y se añadio al Directorio raiz del proyecto
Se creo un nuevo directorio llamado notebooks y dentro se creo el archivo EDA.ipynb
Se procedio a experimentar con el archivo mencionado anteriormente, pero se encontro el error flie not found, despues de investigar se decidio cambiar el archivo csv al directorio notebooks, eliminando asi el error mencionado anteriormente.
Acto seguido se creo el archivo app.py que es en donde elabaramos nuestra aplicacion basada en streamlit.
Se importaron los paquietes antes mencionados y se corrieron en ambiente .conda, el cual arrojo error ya que en ese ambiente no se habia instalado streamlit, por lo cual se procedio a investigar como corregir el codigo de manera correcta para poder aplicarlo sin afectar la ejecucion o la ubicacion de los archivos.
Una vez modificado el codigo para que corra de manera correcta, se procedio a cargar el dataframe con el csv descargado anteriormente. En esta ocasion se modifico el codigo para que pueda encontrar la ubicacion correcta del archivo, de lo contrario mandaria error.
Ya cargada la info del csv se procedio a crearle un titulo y crear los botones faltantes para terminar con la app.py
Se actualizo el readme y aqui estamos escribiendo todo lo sucedido o leyendo, eso dependera del momento en el tiempo o la persona que abra este proyecto.