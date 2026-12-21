# Mathematical Physics and Computational Biology
Programa académico V3.1: 40 módulos, 2.975 horas; M01, M02, M03, M04 y M05 desarrollados y en revisión; 35 módulos planificados.

- Sitio previsto: https://jccabreralosada.github.io/mathematical-physics-computational-biology/
- Normas: [docs/governance](docs/governance/).
- Manifiesto editorial: [modules/manifest.json](modules/manifest.json).

## Ejecución local
Instalar [Quarto 1.8.27](https://github.com/quarto-dev/quarto-cli/releases/tag/v1.8.27) y Python 3.11+; no se requieren paquetes Python adicionales en esta fase.
```sh
python scripts/navigation.py
python scripts/navigation.py --check
python scripts/validate.py source
python -m unittest discover -s tests
quarto check
quarto render
python scripts/validate.py output
quarto preview
```
Los cambios se integran por PR y squash, no por push directo a main. El despliegue Pages utiliza un artefacto estático, sin servidor ni servicios adicionales de pago. La licencia del contenido original y código queda pendiente de aceptación expresa.

## Plantilla académica
La vista previa técnica es `template-preview.qmd`. Los archivos en `templates/` son esqueletos editoriales no renderizados; los contratos en `schemas/` se aplicarán a las fichas reales al incorporar módulos. Para aprobar una lección hace falta revisión científica, fuentes verificadas, ejecución de prácticas y validación visual; el CI de infraestructura no sustituye esos controles.
