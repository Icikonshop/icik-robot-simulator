# ICIK Robot Simulator

![Illustration conceptuelle d'un environnement robotique virtuel / Conceptual virtual robotics environment](assets/simulator-hero.png)

*Concept artwork; not an implemented product, technical drawing or evidence of hardware capability. / Illustration conceptuelle, non représentative d'un produit réalisé, d'un plan technique ou d'une capacité matérielle vérifiée.*

**Imagine. Simulate. Validate. / Imaginer. Simuler. Valider.**

## English

An early community simulator prototype for deterministic, offline, virtual scenarios. The initial text-based environment models a single fictional point on a 2D grid, boundary and obstacle rejection, terminal stop and an event trace. It is not a physics engine, actual robot controller or evidence of physical safety.

## Français

Prototype communautaire de simulation virtuelle hors ligne et déterministe. Le premier environnement textuel représente un point fictif sur une grille 2D, le refus des obstacles et limites, l'arrêt terminal et un journal d'événements. Ce n'est ni un moteur physique, ni un contrôleur de robot réel, ni une preuve de sécurité physique.

## Run / Exécuter

Use an isolated Python environment. / Utiliser un environnement Python isolé.

```sh
python -m pip install -r requirements.txt
python simulator.py examples/obstacle-and-stop.json
python -m unittest discover -s tests -v
```

Expected final position / Position finale attendue: x=1, y=1, stopped=true. Six event records include boundary rejection, obstacle rejection and ignored movement after stop.

## Planned / Envisagé

Virtual sensors, more scenarios, visual environments and evaluation of ROS 2/Gazebo/Webots. No adoption of these frameworks or hardware compatibility announced. / Capteurs virtuels, scénarios, environnement visuel et évaluation de ROS 2/Gazebo/Webots. Aucun choix de framework ni compatibilité matérielle annoncé.

[Specifications](https://github.com/Icikonshop/icik-robotics-specifications) · [Components](https://github.com/Icikonshop/icik-robot-components) · [Connectors](https://github.com/Icikonshop/icik-robot-connectors) · [Community](https://github.com/Icikonshop/icik-robotics-community)

[Contribution](CONTRIBUTING.md) · [Licensing / Licences](LICENSING.md) · [Roadmap](ROADMAP.md) · [Security / Sécurité](SECURITY.md)
