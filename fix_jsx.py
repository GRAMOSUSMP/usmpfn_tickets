import os
import re

app_js_path = r'c:\Users\Administrador\Desktop\test\public\js\app.js'
with open(app_js_path, 'r', encoding='utf-8') as f:
    content = f.read()

router_pattern = re.compile(r'function Router\(\) \{.*?\n\}', re.DOTALL)
new_router = """function Router() {
  const { user, page } = useApp();
  if (!user) return React.createElement("div", {style: {padding: '50px', textAlign: 'center'}}, "Iniciando sesión...");
  const rol = user.rol;
  
  if (page === "new-ticket") return React.createElement(NewTicketPage, null);
  if (page === "my-tickets") return React.createElement(MyTicketsPage, null);
  if (page === "all-tickets") return React.createElement(AllTicketsPage, null);
  if (page === "inbox") return React.createElement(InboxTecnico, null);
  if (page === "notifications") return React.createElement(NotificationsPage, null);
  if (page === "assign") return React.createElement(AssignPage, null);
  if (page === "reports") return React.createElement(ReportsPage, null);
  if (page === "user-mgmt") return rol === "administrador" ? React.createElement(UserMgmtPage, null) : React.createElement(DashboardAdmin, null);
  
  // dashboard
  if (rol === "usuario") return React.createElement(DashboardUsuario, null);
  if (rol === "tecnico") return React.createElement(DashboardTecnico, null);
  return React.createElement(DashboardAdmin, null);
}"""

content = router_pattern.sub(new_router, content)

with open(app_js_path, 'w', encoding='utf-8') as f:
    f.write(content)
print("Router replaced.")
