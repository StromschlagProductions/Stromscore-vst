import pathlib,sys,unittest
sys.path.insert(0,str(pathlib.Path(__file__).resolve().parents[1]/'scripts'))
from forward_comparison import assert_forward_equal
class OracleTests(unittest.TestCase):
 def test_equal(self):
  x=(b'0,1,1,60,80,0\n1,1,1,60,0,0\n',b'state=1',{'.mid':b'MThd'});assert_forward_equal(x,x,'same')
 def test_all_material_differences_fail(self):
  original=(b'on\noff\n',b'CC1=60;CC11=100',{'.mid':b'MThd;events'})
  for changed in [(b'off\non\n',original[1],original[2]),(b'on\n',original[1],original[2]),(b'on:velocity81\noff\n',original[1],original[2]),(original[0],b'CC1=61;CC11=100',original[2]),(original[0],original[1],{'.mid':b'MThd;different'}),(original[0],original[1],{})]:
   with self.subTest(changed=changed):
    with self.assertRaises(AssertionError):assert_forward_equal(original,changed,'changed')
if __name__=='__main__':unittest.main()
