#pragma once
#include <iostream>
// Round-trip every event position: default ostream precision can hide
// sub-millisecond offsets late in the trace. Offline diagnostic formatting only.
inline const bool m6ExactDiagnosticPrecision=[](){std::cout.precision(17);return true;}();
