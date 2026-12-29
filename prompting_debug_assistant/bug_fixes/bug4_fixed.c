#include <assert.h>
#include <stdio.h>
#include <string.h>

void build_greeting(const char *username, char *output, size_t output_size) {
    const char *prefix = "Hello, ";
    if (output == NULL || output_size == 0) {
        return;
    }
    snprintf(output, output_size, "%s%s", prefix, username ? username : "");
}

int main(void) {
    char buffer[64];
    build_greeting("Elcin_Developer_Account", buffer, sizeof(buffer));
    assert(strcmp(buffer, "Hello, Elcin_Developer_Account") == 0);
    printf("Greeting: %s\n", buffer);

    char small_buffer[12];
    build_greeting("Elcin_Developer_Account", small_buffer, sizeof(small_buffer));
    assert(strlen(small_buffer) < sizeof(small_buffer));
    printf("Truncated: %s\n", small_buffer);
    return 0;
}
