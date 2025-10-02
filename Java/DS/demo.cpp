#include <iostream>
using namespace std;

int main() {
    int m, n; 

    cout << "Enter the number of rows:\n";
    cin >> m;
    cout << "Enter the number of columns:\n";
    cin >> n;
    int original[m][n]; 

    // Input matrix
    for (int i = 0; i < m; i++) {
        for (int j = 0; j < n; j++) {
            cout << "Enter element at position [" << i + 1 << "][" << j + 1 << "]: ";
            cin >> original[i][j];
        }
    }

    // Display entered matrix
    cout << "\nEntered Matrix:\n";
    for (int i = 0; i < m; i++) {
        for (int j = 0; j < n; j++) {
            cout << original[i][j] << "\t";
        }
        cout << "\n";
    }

    // Count non-zero elements
    int count = 0;
    for (int i = 0; i < m; i++)
        for (int j = 0; j < n; j++)
            if (original[i][j] != 0)
                count++;

    float threshold = (m * n) * 0.5;
    if (count < threshold) {
        cout << "\nThe matrix can be represented as a sparse matrix.\n";
        int sparse[count + 1][3]; 
        sparse[0][0] = m;
        sparse[0][1] = n;
        sparse[0][2] = count;

        int k = 1;
        for (int i = 0; i < m; i++) {
            for (int j = 0; j < n; j++) {
                if (original[i][j] != 0) {
                    sparse[k][0] = i;
                    sparse[k][1] = j;
                    sparse[k][2] = original[i][j];
                    k++;
                }
            }
        }

        // Display sparse matrix
        cout << "\nSPARSE MATRIX REPRESENTATION:\n";
        cout << "ROW\tCOLUMN\tVALUE\n";
        for (int i = 0; i <= count; i++) {
            cout << sparse[i][0] << "\t" << sparse[i][1] << "\t" << sparse[i][2] << "\n";
        }

        // Transpose of sparse matrix
        int transpose[count + 1][3];
        transpose[0][0] = sparse[0][1]; 
        transpose[0][1] = sparse[0][0]; 
        transpose[0][2] = sparse[0][2]; 

        int idx = 1;
        for (int col = 0; col < n; col++) {
            for (int i = 1; i <= count; i++) {
                if (sparse[i][1] == col) {
                    transpose[idx][0] = sparse[i][1];  
                    transpose[idx][1] = sparse[i][0]; 
                    transpose[idx][2] = sparse[i][2];
                    idx++;
                }
            }
        }

        // Display transpose sparse matrix
        cout << "\nTRANSPOSE OF SPARSE MATRIX:\n";
        cout << "ROW\tCOLUMN\tVALUE\n";
        for (int i = 0; i <= count; i++) {
            cout << transpose[i][0] << "\t" << transpose[i][1] << "\t" << transpose[i][2] << "\n";
        }
    } else {
        cout << "\nThe matrix cannot be represented as a sparse matrix.\n";
    }


   

    return 0;
}





