#include <iostream>
#include <graphics.h>
#include <conio>
#include <dos>
#include <stdlib>
#include <stdio>
using std namespace;

// --- CONFIGURATION ---
// Grid dimensions
#define GRID_Z 15
#define GRID_Y 30
#define GRID_X 40

// --- GLOBAL VARIABLES ---
// The two grids for double-buffering the simulation state
int grid[GRID_Z][GRID_Y][GRID_X];
int newGrid[GRID_Z][GRID_Y][GRID_X];

// Simulation state
int isPaused = 1;         // Start paused
int currentZ = GRID_Z / 2; // Start viewing the middle slice
long generation = 0;
int simDelay = 100;       // Delay in milliseconds

// --- RULESETS ---
// A structure to define the rules for a simulation
struct RuleSet {
    char name[20];
    int birth[10];      // Neighbor counts for a dead cell to become alive
    int survive[10];    // Neighbor counts for a live cell to survive
    int birthCount;
    int surviveCount;
};

// Define different rule sets for 3D
RuleSet rules[3];
int currentRuleSet = 0;

// --- FUNCTION PROTOTYPES ---
void initializeRules();
void clearGrid();
void initPattern_Random();
void initPattern_Cube();
void initPattern_Cross();
void initPattern_3DGlider();
void countNeighbors(int z, int y, int x, int& neighbors);
void updateGrid();
void drawGrid();
void drawUI();
void handleInput();
void runSimulation();

// --- MAIN FUNCTION ---
void main() {
    int patternChoice, ruleChoice;

    clrscr();
    cout << "--- 3D Conway's Game of Life ---" << endl;
    cout << "Select an initial pattern:" << endl;
    cout << "1. Random Fill" << endl;
    cout << "2. Small Cube" << endl;
    cout << "3. 3D Cross" << endl;
    cout << "4. 3D Glider" << endl;
    cout << "Enter choice: ";
    cin >> patternChoice;

    initializeRules();
    cout << "\nSelect a ruleset:" << endl;
    for(int i = 0; i < 3; i++) {
        cout << i+1 << ". " << rules[i].name << endl;
    }
    cout << "Enter choice: ";
    cin >> ruleChoice;
    currentRuleSet = ruleChoice - 1;
    if (currentRuleSet < 0 || currentRuleSet > 2) currentRuleSet = 0;

    clearGrid();
    switch (patternChoice) {
        case 1: initPattern_Random(); break;
        case 2: initPattern_Cube(); break;
        case 3: initPattern_Cross(); break;
        case 4: initPattern_3DGlider(); break;
        default: initPattern_Random(); break;
    }

    runSimulation();
}

// --- SIMULATION & GRAPHICS ---
void runSimulation() {
    int gdriver = DETECT, gmode;
    // IMPORTANT: Change "C:\\TC\\BGI" if your Turbo C installation is elsewhere
    initgraph(&gdriver, &gmode, "C:\\TC\\BGI");
    int errorcode = graphresult();
    if (errorcode != grOk) {
        cout << "Graphics error: " << grapherrormsg(errorcode) << endl;
        cout << "Press any key to exit...";
        getch();
        return;
    }

    while (1) {
        handleInput();

        if (!isPaused) {
            updateGrid();
            generation++;
        }

        cleardevice();
        drawGrid();
        drawUI();
        delay(simDelay);
    }

    closegraph();
}

// --- INITIALIZATION ---
void initializeRules() {
    // Rule 1: "Amoeba" - Stable, growing structures
    strcpy(rules[0].name, "Amoeba (B5-7/S5-8)");
    rules[0].birth[0] = 5; rules[0].birth[1] = 6; rules[0].birth[2] = 7;
    rules[0].birthCount = 3;
    rules[0].survive[0] = 5; rules[0].survive[1] = 6; rules[0].survive[2] = 7; rules[0].survive[3] = 8;
    rules[0].surviveCount = 4;

    // Rule 2: "Explosive Growth"
    strcpy(rules[1].name, "Explosive (B4/S5)");
    rules[1].birth[0] = 4;
    rules[1].birthCount = 1;
    rules[1].survive[0] = 5;
    rules[1].surviveCount = 1;

    // Rule 3: "2D Rules in 3D" - Often dies out quickly
    strcpy(rules[2].name, "Classic 2D (B3/S2,3)");
    rules[2].birth[0] = 3;
    rules[2].birthCount = 1;
    rules[2].survive[0] = 2; rules[2].survive[1] = 3;
    rules[2].surviveCount = 2;
}

void clearGrid() {
    for (int z = 0; z < GRID_Z; z++) {
        for (int y = 0; y < GRID_Y; y++) {
            for (int x = 0; x < GRID_X; x++) {
                grid[z][y][x] = 0;
            }
        }
    }
}

void initPattern_Random() {
    randomize();
    for (int z = 0; z < GRID_Z; z++) {
        for (int y = 0; y < GRID_Y; y++) {
            for (int x = 0; x < GRID_X; x++) {
                if(random(100) < 20) // 20% chance of being alive
                    grid[z][y][x] = 1;
            }
        }
    }
}

void initPattern_Cube() {
    int cz = GRID_Z / 2, cy = GRID_Y / 2, cx = GRID_X / 2;
    for (int i = -1; i <= 1; i++)
        for (int j = -1; j <= 1; j++)
            for (int k = -1; k <= 1; k++)
                grid[cz+i][cy+j][cx+k] = 1;
}

void initPattern_Cross() {
    int cz = GRID_Z / 2, cy = GRID_Y / 2, cx = GRID_X / 2;
    for (int i = -3; i <= 3; i++) {
        grid[cz+i][cy][cx] = 1;
        grid[cz][cy+i][cx] = 1;
        grid[cz][cy][cx+i] = 1;
    }
}

void initPattern_3DGlider() {
    int cz = GRID_Z/2, cy = GRID_Y/2, cx = GRID_X/2;
    grid[cz][cy+1][cx] = 1;
    grid[cz+1][cy+1][cx] = 1;
    grid[cz+1][cy][cx+1] = 1;
    grid[cz+1][cy][cx] = 1;
    grid[cz+1][cy-1][cx] = 1;
}

// --- CORE LOGIC ---
void countNeighbors(int z, int y, int x, int& neighbors) {
    neighbors = 0;
    for (int dz = -1; dz <= 1; dz++) {
        for (int dy = -1; dy <= 1; dy++) {
            for (int dx = -1; dx <= 1; dx++) {
                if (dz == 0 && dy == 0 && dx == 0) continue;

                int nz = (z + dz + GRID_Z) % GRID_Z;
                int ny = (y + dy + GRID_Y) % GRID_Y;
                int nx = (x + dx + GRID_X) % GRID_X;

                if (grid[nz][ny][nx] == 1) {
                    neighbors++;
                }
            }
        }
    }
}

int isMember(int value, int arr[], int size) {
    for(int i = 0; i < size; i++) {
        if(arr[i] == value) return 1;
    }
    return 0;
}

void updateGrid() {
    for (int z = 0; z < GRID_Z; z++) {
        for (int y = 0; y < GRID_Y; y++) {
            for (int x = 0; x < GRID_X; x++) {
                int neighbors;
                countNeighbors(z, y, x, neighbors);

                if (grid[z][y][x] == 1) { // If cell is alive
                    if (isMember(neighbors, rules[currentRuleSet].survive, rules[currentRuleSet].surviveCount)) {
                        newGrid[z][y][x] = 1; // It survives
                    } else {
                        newGrid[z][y][x] = 0; // It dies
                    }
                } else { // If cell is dead
                    if (isMember(neighbors, rules[currentRuleSet].birth, rules[currentRuleSet].birthCount)) {
                        newGrid[z][y][x] = 1; // It's born
                    } else {
                        newGrid[z][y][x] = 0; // Stays dead
                    }
                }
            }
        }
    }

    // Copy newGrid back to grid
    for (int z = 0; z < GRID_Z; z++) {
        for (int y = 0; y < GRID_Y; y++) {
            for (int x = 0; x < GRID_X; x++) {
                grid[z][y][x] = newGrid[z][y][x];
            }
        }
    }
}

// --- DRAWING & UI ---
void drawGrid() {
    int cellWidth = 10;
    int cellHeight = 10;

    for (int y = 0; y < GRID_Y; y++) {
        for (int x = 0; x < GRID_X; x++) {
            if (grid[currentZ][y][x] == 1) {
                setfillstyle(SOLID_FILL, GREEN);
                bar(x * cellWidth, y * cellHeight, (x + 1) * cellWidth, (y + 1) * cellHeight);
            }
        }
    }

    // Draw grid lines
    setcolor(DARKGRAY);
    for (int y = 0; y <= GRID_Y; y++) {
        line(0, y * cellHeight, GRID_X * cellWidth, y * cellHeight);
    }
    for (int x = 0; x <= GRID_X; x++) {
        line(x * cellWidth, 0, x * cellWidth, GRID_Y * cellHeight);
    }
}

void drawUI() {
    char buffer[80];
    int ui_x = GRID_X * 10 + 20;

    setcolor(WHITE);
    settextstyle(DEFAULT_FONT, HORIZ_DIR, 1);

    sprintf(buffer, "3D GAME OF LIFE");
    outtextxy(ui_x, 20, buffer);

    sprintf(buffer, "Generation: %ld", generation);
    outtextxy(ui_x, 50, buffer);

    sprintf(buffer, "Viewing Slice (Z): %d / %d", currentZ + 1, GRID_Z);
    outtextxy(ui_x, 70, buffer);

    sprintf(buffer, "Speed: %dms", simDelay);
    outtextxy(ui_x, 90, buffer);

    if (isPaused) {
        setcolor(YELLOW);
        sprintf(buffer, "--- PAUSED ---");
        outtextxy(ui_x, 120, buffer);
    }

    setcolor(CYAN);
    outtextxy(ui_x, 150, "--- CONTROLS ---");
    setcolor(WHITE);
    outtextxy(ui_x, 170, "Space - Play/Pause");
    outtextxy(ui_x, 185, "Enter - Step Forward");
    outtextxy(ui_x, 200, "Up/Dn - Change Z Slice");
    outtextxy(ui_x, 215, "PgUp/PgDn - Change Speed");
    outtextxy(ui_x, 230, "R - Change Ruleset");
    outtextxy(ui_x, 245, "C - Clear Grid");
    outtextxy(ui_x, 260, "Esc - Exit");

    setcolor(CYAN);
    outtextxy(ui_x, 290, "--- ACTIVE RULE ---");
    setcolor(WHITE);
    sprintf(buffer, "%s", rules[currentRuleSet].name);
    outtextxy(ui_x, 310, buffer);
}

// --- INPUT HANDLING ---
void handleInput() {
    if (kbhit()) {
        char key = getch();
        if (key == 0) { // Extended key
            key = getch();
            switch (key) {
                case 72: // Up Arrow
                    currentZ = (currentZ + 1) % GRID_Z;
                    break;
                case 80: // Down Arrow
                    currentZ = (currentZ - 1 + GRID_Z) % GRID_Z;
                    break;
                case 73: // Page Up
                    simDelay -= 10;
                    if (simDelay < 0) simDelay = 0;
                    break;
                case 81: // Page Down
                    simDelay += 10;
                    break;
            }
        } else {
            switch (key) {
                case 27: // Esc
                    closegraph();
                    exit(0);
                    break;
                case ' ': // Spacebar
                    isPaused = !isPaused;
                    break;
                case 13: // Enter
                    if(isPaused) {
                        updateGrid();
                        generation++;
                    }
                    break;
                case 'r':
                case 'R':
                    currentRuleSet = (currentRuleSet + 1) % 3;
                    break;
                case 'c':
                case 'C':
                    clearGrid();
                    generation = 0;
                    isPaused = 1;
                    break;
            }
        }
    }
}
