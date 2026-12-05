#define main matrix_main
#include "probe.cpp"
#undef main
int main(){std::cout<<"case,style,ppq,id,slot,root,type,wendung_tick,chord_base,scene_tick,phrase,running,claims,lock,idea,needs_entry,entries,motifs,last_bass,chord_start,chord_end,ons,offs,event_hash\n";
 for(int style:{0,3,5,6})for(bool hold:{false,true}){Run r(style);for(int bar=0;bar<7;++bar){r.s.x=bar%2?.9f:.1f;r.s.z=(bar%3)*.4f;r.play(bar*4.,(bar+1)*4.);}r.play(28.,29.5);if(hold)r.s.harmonyLock=true;r.block(true);r.stop();r.q=0;r.play(0,.25);r.snap("future-start");int slot=r.g->chordInWendung();while(r.q<40){r.block(true);if(slot!=r.g->chordInWendung()){slot=r.g->chordInWendung();r.snap("future-change");}}r.stop();if(r.broken)throw 8;}
}
