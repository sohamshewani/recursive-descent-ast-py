```c
// vm.h
#ifndef VM_H
#define VM_H

#include "ast.h"

void execute(ASTNode* ast); // Function to interpret the AST and generate bytecode

#endif
