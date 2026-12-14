from b3 import *
hi=[k for k in todo if 'smc_mm_hierarchy_ja/' in k]
sm=[k for k in todo if 'smc_sm_text_ja/' in k or 'get_item_ja/' in k or 'panel_ja/' in k and 'result' not in k]
if __name__=='__main__':
 for i in [2,3,6,7,8,18,47,58,71,72,81,82,84,99,100,105,106,111,112,113,114,115,138,190,193,200,248,250,256]:
  k=keys[i];print(i,k.split('/')[-1],original(k).size,sheet[k][2])
 grid(hi,'hi',6,172,44);grid(sm,'sm',3,345,49)
