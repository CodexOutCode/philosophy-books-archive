"""Manual-only regression for H/X06 semantic aliases after application reordering.

Run: python -m unittest -v tools/test_h_semantic_guard.py
No network, CI, files modified, or Obsidian import implied.
"""
import copy
import unittest
from h_canvas_semantic_guard import compare


class SemanticTests(unittest.TestCase):
    def setUp(self):
        self.graph = {'edges': [
            {'source':'A','target':'B','type':'machine','direction':'none'},
            {'source':'B','target':'C','type':'exact','direction':'forward'}
        ]}
        self.canvas = {'nodes': [
            {'id':n, 'text':n, 'x':0, 'y':0} for n in ('A','B','C')
        ],'edges': [
            {'id':'e1','fromNode':'A','toNode':'B','toEnd':'none','label':'中文别名'},
            {'id':'e2','fromNode':'B','toNode':'C','toEnd':'arrow','label':'exact'}
        ]}
        self.mapping = {'mappings': [
            {'canvas_edge_id':'e1','semantic_type':'machine',
             'visible_label':'中文别名','from':'A','to':'B'}
        ]}

    def test_original_pairing(self):
        self.assertEqual(compare(self.graph,self.canvas,self.mapping)['status'], 'PASS')

    def test_application_reorders_arrays(self):
        altered=copy.deepcopy(self.canvas)
        altered['edges'].reverse()
        altered['nodes'].reverse()
        self.assertEqual(compare(self.graph,altered,self.mapping,altered)['status'], 'PASS')

    def test_changed_arrow_is_detected(self):
        altered=copy.deepcopy(self.canvas)
        altered['edges'][1]['toEnd']='none'
        self.assertEqual(compare(self.graph,altered,self.mapping)['status'], 'FAIL')

    def test_changed_semantic_alias_is_detected(self):
        altered=copy.deepcopy(self.canvas)
        altered['edges'][0]['label']='另一种解释'
        self.assertEqual(compare(self.graph,altered,self.mapping)['status'], 'FAIL')

    def test_candidate_changes_node_content(self):
        altered=copy.deepcopy(self.canvas)
        altered['nodes'][0]['text']='different'
        self.assertEqual(compare(self.graph,self.canvas,self.mapping,altered)['status'], 'FAIL')


if __name__ == '__main__':
    unittest.main()
