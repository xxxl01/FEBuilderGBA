// Headless GBA server over stdin/stdout (libmgba). One command per line.
//   run N | key MASK HOLD RELEASE | read HEXADDR LEN | shot PATH | save PATH | load PATH
// Every command answers one line: "ok [hex]" or "err <reason>".
#include <mgba/core/core.h>
#include <mgba/core/config.h>
#include <mgba/core/log.h>
#include <stdarg.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static void nolog(struct mLogger* l, int c, enum mLogLevel lv, const char* f, va_list a) {}
static struct mLogger lg = {.log = nolog};

int main(int argc, char** argv) {
    if (argc != 2 && argc != 3) { fprintf(stderr, "usage: gbaserv ROM [FRAMESKIP]\n"); return 2; }
    mLogSetDefaultLogger(&lg);
    struct mCore* core = mCoreFind(argv[1]);
    if (!core) { fprintf(stderr, "no core\n"); return 1; }
    core->init(core);
    mCoreInitConfig(core, NULL);
    unsigned w, h; core->desiredVideoDimensions(core, &w, &h);
    color_t* buf = calloc(w * h, sizeof(color_t));
    core->setVideoBuffer(core, buf, w);
    if (!mCoreLoadFile(core, argv[1])) { fprintf(stderr, "load fail\n"); return 1; }
    if (argc == 3) { /* helpers that never take screenshots skip drawing */
        mCoreConfigSetIntValue(&core->config, "frameskip", atoi(argv[2]));
        mCoreConfigMap(&core->config, &core->opts);
        core->loadConfig(core, &core->config);
    }
    core->reset(core);
    size_t ssize = core->stateSize(core);
    unsigned char* state = malloc(ssize);
    char line[4096];
    while (fgets(line, sizeof line, stdin)) {
        char cmd[16] = {0}, path[3900] = {0};
        unsigned a = 0, b = 0, c = 0;
        line[strcspn(line, "\n")] = 0;
        sscanf(line, "%15s", cmd);
        if (!strcmp(cmd, "run") && sscanf(line, "%*s %u", &a) == 1) {
            while (a--) core->runFrame(core);
            puts("ok");
        } else if (!strcmp(cmd, "key") && sscanf(line, "%*s %u %u %u", &a, &b, &c) == 3) {
            core->setKeys(core, a); while (b--) core->runFrame(core);
            core->setKeys(core, 0); while (c--) core->runFrame(core);
            puts("ok");
        } else if (!strcmp(cmd, "read") && sscanf(line, "%*s %x %u", &a, &b) == 2) {
            fputs("ok ", stdout);
            for (unsigned i = 0; i < b; i++) printf("%02x", core->busRead8(core, a + i) & 0xFF);
            putchar('\n');
        } else if (!strcmp(cmd, "shot") && sscanf(line, "%*s %3899[^\n]", path) == 1) {
            FILE* f = fopen(path, "wb");
            if (!f) puts("err open");
            else {
                fprintf(f, "P6\n%u %u\n255\n", w, h);
                for (unsigned i = 0; i < w * h; i++) { unsigned v = buf[i]; fputc(v & 0xFF, f); fputc((v >> 8) & 0xFF, f); fputc((v >> 16) & 0xFF, f); }
                fclose(f); puts("ok");
            }
        } else if (!strcmp(cmd, "save") && sscanf(line, "%*s %3899[^\n]", path) == 1) {
            FILE* f = fopen(path, "wb");
            if (!f || !core->saveState(core, state) || fwrite(state, 1, ssize, f) != ssize) puts("err save");
            else puts("ok");
            if (f) fclose(f);
        } else if (!strcmp(cmd, "load") && sscanf(line, "%*s %3899[^\n]", path) == 1) {
            FILE* f = fopen(path, "rb");
            if (!f || fread(state, 1, ssize, f) != ssize || !core->loadState(core, state)) puts("err load");
            else puts("ok");
            if (f) fclose(f);
        } else puts("err bad command");
        fflush(stdout);
    }
    core->deinit(core); return 0;
}
