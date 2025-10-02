#include "Herbivore.h"


Herbivore::Herbivore(int x, int y) : Entity(x, y) {
shape.setSize({8, 8});
shape.setFillColor(sf::Color::Blue);
shape.setPosition(pos.x * 8, pos.y * 8);
}


void Herbivore::update() {
// Later: move towards plants
}


void Herbivore::draw(sf::RenderWindow& window) {
window.draw(shape);
}