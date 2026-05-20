<!DOCTYPE html>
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
  window.INITIAL_USER = {
    "id": "t1",
    "nombre": "Diego Ramos Pérez",
    "apellido": "Ramos Pérez",
    "rol": "tecnico",
    "area": "Soporte Técnico",
    "email": "dramos@usmp.pe",
    "codigo": "TEC001",
    "avatar": "DR",
    "activo": true,
    "especialidad": "Hardware",
    "tipo": "tecnico"
};
</script>
</head>
<body>
<div id="root"></div>

<!-- Usualmente compilarás React, pero usando script normal por ahora para pruebas -->
<!-- Nota: Para que React lea el script (sintaxis ReactJS original compillada por babel) -->
<script src="/public/js/app.js"></script>
</body>
</html>
