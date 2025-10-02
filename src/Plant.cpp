#include "Plant.h"


Plant::Plant(int x, int y) : Entity(x, y) {
shape.setRadius(4);
shape.setFillColor(sf::Color::Green);
shape.setPosition(pos.x * 8, pos.y * 8);
}


void Plant::update() {
// Plants could spread or wither later
}


void Plant::draw(sf::RenderWindow& window) {
window.draw(shape);
}