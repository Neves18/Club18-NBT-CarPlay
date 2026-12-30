// SPDX-License-Identifier: GPL-3.0-only
// Test invalid actions with a disposable fake filesystem, never the car.
#include "settings.hpp"
#include <assert.h>
#include <limits.h>
#include <string>
int main() {
    char dir[]="/tmp/nbt-settings-pt-XXXXXX";
    assert(mkdtemp(dir));
    std::string base(dir), pkg=base+settings::kPkgDir, ram=base+"/fs/ram3";
    assert(system(("mkdir -p "+pkg+"slot-a "+pkg+"slot-b "+ram).c_str())==0);
    settings::g_top=dir;
    using namespace settings;
    // Every choice: invalid index must not clear, change or create flags.
    for(int i=0;i<kChoiceCount;++i){
        const Choice& c=kChoices[i];
        choiceSet(c,(c.def+1)%c.n);
        const int before=choiceGet(c);
        choiceSet(c,-1); choiceSet(c,c.n); choiceSet(c,INT_MAX);
        assert(choiceGet(c)==before);
    }
    choiceSet(kGain,9);
    choiceSet(kGain,-1); choiceSet(kGain,17);
    assert(choiceGet(kGain)==9);
    writeGainLive(9);
    writeGainLive(-1); writeGainLive(17);
    char path[160];snprintf(path,sizeof(path),"%s%s",dir,kGainLive);
    FILE* f=fopen(path,"r"); assert(f);
    char got[20];assert(fgets(got,sizeof(got),f));fclose(f);
    assert(!strcmp(got,"3\n"));
    slotChoose('b'); slotChoose('/'); slotChoose('x');
    assert(slotSelected()=='b');
    settings::g_top="";
    // mkdtemp above supplies a fixed-prefix, private directory, not user input.
    assert(system(("rm -rf -- "+base).c_str())==0);
    puts("PASS: invalid choices, gain and slots leave stored settings intact");
}
