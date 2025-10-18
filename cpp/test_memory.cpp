#include <iostream>
#include <sys/resource.h>
#include <vector>
#include <complex>

using namespace std;

double getMemoryUsageMB() {
    struct rusage usage;
    getrusage(RUSAGE_SELF, &usage);
    return usage.ru_maxrss / 1024.0 / 1024.0;
}

int main() {
    cout << "Initial memory: " << getMemoryUsageMB() << " MB" << endl;
    
    // Allocate 4 qubit state vector: 2^4 = 16 complex numbers
    vector<complex<double>> state1(16);
    cout << "After 4-qubit allocation: " << getMemoryUsageMB() << " MB" << endl;
    
    // Allocate 8 qubit state vector: 2^8 = 256 complex numbers
    vector<complex<double>> state2(256);
    cout << "After 8-qubit allocation: " << getMemoryUsageMB() << " MB" << endl;
    
    // Allocate 16 qubit state vector: 2^16 = 65536 complex numbers
    vector<complex<double>> state3(65536);
    cout << "After 16-qubit allocation: " << getMemoryUsageMB() << " MB" << endl;
    
    return 0;
}
