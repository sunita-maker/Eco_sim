#include "Carnivore.h"


Carnivore::Carnivore(int x, int y) : Entity(x, y) {
shape.setRadius(4);
shape.setFillColor(sf::Color::Red);
shape.setPosition(pos.x * 8, pos.y * 8);
}


void Carnivore::update() {
// Later: hunt herbivores
}


void Carnivore::draw(sf::RenderWindow& window) {
window.draw(shape);
}