#pragma once
#include "Entity.h"


class Herbivore : public Entity {
public:
Herbivore(int x, int y);
void update() override;
void draw(sf::RenderWindow& window) override;
private:
sf::RectangleShape shape;
};