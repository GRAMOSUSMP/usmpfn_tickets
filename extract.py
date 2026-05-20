import os
import re

html_file = r'c:\Users\Administrador\Desktop\test\HelpDesk_USMP_12.html'
with open(html_file, 'r', encoding='utf-8') as f:
    content = f.read()

# Make dirs
os.makedirs(r'c:\Users\Administrador\Desktop\test\public\css', exist_ok=True)
os.makedirs(r'c:\Users\Administrador\Desktop\test\public\js', exist_ok=True)
os.makedirs(r'c:\Users\Administrador\Desktop\test\resources\views\soporte', exist_ok=True)

# CSS
css_match = re.search(r'<style>(.*?)</style>', content, re.DOTALL)
if css_match:
    with open(r'c:\Users\Administrador\Desktop\test\public\css\style.css', 'w', encoding='utf-8') as f:
        f.write(css_match.group(1).strip())

# JS
js_matches = re.findall(r'<script>(.*?)</script>', content, re.DOTALL)
react_js = js_matches[1] # The second script tag contains the React logic

# In react_js, remove LoginScreen completely
login_pattern = re.compile(r'// ══════════════════════════════════════════════════════════\n// LOGIN SCREEN.*?(?=// ══════════════════════════════════════════════════════════\n// SIDEBAR)', re.DOTALL)
react_js = login_pattern.sub('', react_js)

# Replace Router logic
router_pattern = re.compile(r'function Router\(\) \{.*?\n\}', re.DOTALL)
new_router = """function Router() {
  const { user, page } = useApp();
  if (!user) return <div style={{padding: '50px', textAlign: 'center'}}>Iniciando sesión...</div>;
  const rol = user.rol;
  
  if (page === "new-ticket") return <NewTicketPage />;
  if (page === "my-tickets") return <MyTicketsPage />;
  if (page === "all-tickets") return <AllTicketsPage />;
  if (page === "inbox") return <InboxTecnico />;
  if (page === "notifications") return <NotificationsPage />;
  if (page === "assign") return <AssignPage />;
  if (page === "reports") return <ReportsPage />;
  if (page === "user-mgmt") return rol === "administrador" ? <UserMgmtPage /> : <DashboardAdmin />;
  
  // dashboard
  if (rol === "usuario") return <DashboardUsuario />;
  if (rol === "tecnico") return <DashboardTecnico />;
  return <DashboardAdmin />;
}"""
react_js = router_pattern.sub(new_router, react_js)

# AppProvider modification to use window.INITIAL_USER
app_provider_pattern = re.compile(r'const \[user, setUser\] = useState\(null\);')
react_js = app_provider_pattern.sub('const [user, setUser] = useState(window.INITIAL_USER || null);', react_js)

# Remove the line `if (!user) return /*#__PURE__*/React.createElement(LoginScreen, null);` just in case there are generated compiled instances
clean_compiled_login = re.compile(r'if \(!user\) return /\*#__PURE__\*/React\.createElement\(LoginScreen, null\);')
react_js = clean_compiled_login.sub('', react_js)

# We will export app.js
with open(r'c:\Users\Administrador\Desktop\test\public\js\app.js', 'w', encoding='utf-8') as f:
    f.write(react_js.strip())

# Create views for each role
base_blade = """<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width,initial-scale=1.0,viewport-fit=cover,maximum-scale=1.0">
<meta name="theme-color" content="#C41230">
<title>HelpDesk – Soporte Técnico USMP Filial Norte</title>

<!-- Libraries -->
<script src="https://unpkg.com/react@18/umd/react.production.min.js"></script>
<script src="https://unpkg.com/react-dom@18/umd/react-dom.production.min.js"></script>
<script src="https://cdnjs.cloudflare.com/ajax/libs/Chart.js/4.4.1/chart.umd.min.js"></script>
<script src="https://cdnjs.cloudflare.com/ajax/libs/xlsx/0.18.5/xlsx.full.min.js"></script>
<link href="https://fonts.googleapis.com/css2?family=DM+Sans:wght@300;400;500;600;700&family=Space+Grotesk:wght@400;500;600;700&display=swap" rel="stylesheet">

<!-- App Styles -->
<link rel="stylesheet" href="/public/css/style.css">

<!-- Inject User -->
<script>
  // En Laravel, esto será generado como:
  // window.INITIAL_USER = @json(auth()->user());
  window.INITIAL_USER = {user_json};
</script>
</head>
<body>
<div id="root"></div>

<!-- Usualmente compilarás React, pero usando script normal por ahora para pruebas -->
<!-- Nota: Para que React lea el script (sintaxis ReactJS original compillada por babel) -->
<script src="/public/js/app.js"></script>
</body>
</html>
"""

usuario_json = '''{
    "id": "u1",
    "nombre": "María López Ruiz",
    "apellido": "López Ruiz",
    "rol": "usuario",
    "area": "Facultad de Derecho",
    "email": "mlopez@usmp.pe",
    "codigo": "USMP001",
    "avatar": "ML",
    "activo": True,
    "tipo": "docente"
}'''.replace('True', 'true')

tecnico_json = '''{
    "id": "t1",
    "nombre": "Diego Ramos Pérez",
    "apellido": "Ramos Pérez",
    "rol": "tecnico",
    "area": "Soporte Técnico",
    "email": "dramos@usmp.pe",
    "codigo": "TEC001",
    "avatar": "DR",
    "activo": True,
    "especialidad": "Hardware",
    "tipo": "tecnico"
}'''.replace('True', 'true')

admin_json = '''{
    "id": "a1",
    "nombre": "Jorge Mendoza Lara",
    "apellido": "Mendoza Lara",
    "rol": "administrador",
    "area": "TI - Coordinación",
    "email": "jmendoza@usmp.pe",
    "codigo": "ADMIN01",
    "avatar": "JM",
    "activo": True,
    "tipo": "administrador"
}'''.replace('True', 'true')

with open(r'c:\Users\Administrador\Desktop\test\resources\views\soporte\tickets-usuario.blade.php', 'w', encoding='utf-8') as f:
    f.write(base_blade.replace('{user_json}', usuario_json))

with open(r'c:\Users\Administrador\Desktop\test\resources\views\soporte\tickets-tecnico.blade.php', 'w', encoding='utf-8') as f:
    f.write(base_blade.replace('{user_json}', tecnico_json))

with open(r'c:\Users\Administrador\Desktop\test\resources\views\soporte\tickets-admin.blade.php', 'w', encoding='utf-8') as f:
    f.write(base_blade.replace('{user_json}', admin_json))

print("Extraction completed!")
