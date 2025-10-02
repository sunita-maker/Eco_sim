#pragma once
#include <SFML/Graphics.hpp>


class Entity {
public:
Entity(int x, int y) : pos(x, y) {}
virtual ~Entity() = default;
virtual void update() = 0;
virtual void draw(sf::RenderWindow& window) = 0;
protected:
sf::Vector2i pos;
};