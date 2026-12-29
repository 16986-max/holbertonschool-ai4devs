#include <stdio.h>
#include <string.h>

void build_greeting(const char *username, char *output, size_t output_size) {
    const char *prefix = "Hello, ";
    strncpy(output, prefix, sizeof(output));
    output[sizeof(output) - 1] = '\0';
    strcat(output, username);
}

int main(void) {
    char buffer[64];
    build_greeting("Elcin_Developer_Account", buffer, sizeof(buffer));
    printf("Greeting: %s\n", buffer);
    return 0;
}
