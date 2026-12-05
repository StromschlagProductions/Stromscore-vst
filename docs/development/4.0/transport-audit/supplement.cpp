#define main matrix_main
#include "probe.cpp"
#undef main
int main(){std::cout<<std::setprecision(12)<<"case,style,ppq,id,slot,root,type,wendung_tick,chord_base,scene_tick,phrase,running,claims,lock,idea,needs_entry,entries,motifs,last_bass,chord_start,chord_end,ons,offs,event_hash\n";
 for(int style=0;style<8;++style){
  Run r(style);r.play(5.5,5.75);r.snap("original-start-5.5");r.play(5.75,21.5);r.stop();r.snap("original-stop-21.5");r.play(5.5,5.75);r.snap("original-return-5.5");r.stop();if(r.broken)throw 9;
  for(bool hold:{false,true}){Run a(style);for(int bar=0;bar<7;++bar){a.s.x=bar%2?.9f:.1f;a.s.z=(bar%3)*.4f;a.play(bar*4.,(bar+1)*4.);}a.play(28.,29.5);if(hold)a.s.harmonyLock=true;a.block(true);a.snap("warm-origin");a.play(0,.25);a.snap("warm-jump-zero");a.stop();if(a.broken)throw 10;}
 }
}
