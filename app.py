import ast
import os
import streamlit as st
from dotenv import load_dotenv

# Configuración de la página de Streamlit
st.set_page_config(
    page_title="App con Login Seguro",
    page_icon="🔐",
    layout="centered"
)

# 1. Cargar y parsear las variables de entorno
load_dotenv()
usuarios_env = os.getenv("usuarios")

if not usuarios_env:
    st.error("🚨 Error: La variable de entorno 'usuarios' no está configurada en el archivo .env")
    st.stop()

try:
    usuarios = ast.literal_eval(usuarios_env)
except Exception as e:
    st.error(f"🚨 Error al procesar el diccionario de usuarios: {e}")
    st.stop()


# 2. Inicializar el estado de la sesión para el login
if "autenticado" not in st.session_state:
    st.session_state["autenticado"] = False
if "usuario_actual" not in st.session_state:
    st.session_state["usuario_actual"] = None


# ==========================================
# PANTALLA DE LOGIN
# ==========================================
if not st.session_state["autenticado"]:
    st.title("🔐 Iniciar Sesión")
    
    # Crear el formulario de login
    with st.form("formulario_login"):
        user_user = st.text_input("Nombre de usuario", placeholder="ej. admin").strip()
        pwd_user = st.text_input("Contraseña", type="password", placeholder="••••••••")
        
        boton_ingresar = st.form_submit_button("Ingresar")
        
        if boton_ingresar:
            # Validar si el usuario existe en el diccionario extraído del .env
            if user_user in usuarios:
                pwd_correcto = usuarios[user_user]
                
                # Verificar si la contraseña coincide
                if pwd_user == pwd_correcto:
                    st.session_state["autenticado"] = True
                    st.session_state["usuario_actual"] = user_user
                    st.rerun()  # Recarga la app para mostrar el contenido protegido
                else:
                    st.error("❌ Contraseña incorrecta")
            else:
                st.error("❌ El usuario ingresado no existe")

# ==========================================
# CONTENIDO PROTEGIDO DE LA APLICACIÓN
# ==========================================
else:
    # Barra lateral con información del usuario y botón de cerrar sesión
    with st.sidebar:
        st.write(f"👤 Usuario: **{st.session_state['usuario_actual']}**")
        if st.button("🚪 Cerrar Sesión", type="secondary"):
            st.session_state["autenticado"] = False
            st.session_state["usuario_actual"] = None
            st.rerun()

    # Contenido principal de tu app
    st.title("🚀 ¡Bienvenido a la Aplicación!")
    st.success(f"Inicio de sesión exitoso. Hola, {st.session_state['usuario_actual']}.")
    
    st.write("Este es el contenido protegido al que solo los usuarios autorizados pueden ver.")
    
    # Aquí puedes meter tus Tabs, consultas de facturas o cualquier lógica previa
    st.info("Espacio reservado para los módulos de tu sistema.")