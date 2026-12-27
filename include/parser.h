```c
// parser.h
#ifndef PARSER_H
#define PARSER_H

#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include "ast.h"

// Define the input string type and error handling
typedef const char* InputString;
typedef struct Error Error;
struct Error {
    int line; // Line number where the error occurred
    int column; // Column number where the error occurred
    const char* message; // The error message
};
void parse(InputString input, ASTNode** ast, Error* error);

#endif
