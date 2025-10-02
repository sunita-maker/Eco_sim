#pragma once
#include "Entity.h"


class Carnivore : public Entity {
public:
Carnivore(int x, int y);
void update() override;
void draw(sf::RenderWindow& window) override;
private:
sf::CircleShape shape;
};