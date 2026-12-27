# Fase 0. Fundamentos de ingeniería de software y Python profesional

**Objetivo:** escribir software Python mantenible, probado y legible, y dejar atrás los scripts aislados.

El estado de cada tema está en [PROGRESO.md](../../PROGRESO.md).

- `notas/`: una nota por tema, con la [plantilla de tema](../../plantillas/tema.md).
- `labs/`: una carpeta por laboratorio, con su código y sus pruebas.

## Laboratorios

- [ ] Diseñar un paquete Python con separación entre dominio,
      infraestructura y entrada/salida.
- [ ] Escribir pruebas unitarias para funciones de transformación.
- [ ] Simular una API externa mediante mocks.
- [ ] Probar escenarios de timeout, respuesta inválida y error HTTP.
- [ ] Incorporar tipado estático, linting y logging.
- [ ] Configurar un flujo de integración continua que ejecute pruebas y
      validaciones.

## Proyecto integrador

Crear una aplicación Python que consuma una API, valide la respuesta,
transforme los registros y los guarde en archivos locales.

Requisitos:

- [ ] Estructura modular.
- [ ] Tipado.
- [ ] Configuración externa.
- [ ] Logging.
- [ ] Excepciones bien diseñadas.
- [ ] Pruebas unitarias e integración.
- [ ] README con instrucciones.
- [ ] Git con ramas y commits coherentes.
- [ ] CI básico.

## Criterios de dominio

La fase se considera dominada cuando se puede:

- [ ] Explicar por qué el código está dividido en módulos.
- [ ] Diseñar pruebas para casos normales y fallos.
- [ ] Sustituir dependencias externas durante los tests.
- [ ] Identificar responsabilidades mal ubicadas.
- [ ] Mantener código tipado, legible y reproducible.
- [ ] Justificar decisiones de diseño.
