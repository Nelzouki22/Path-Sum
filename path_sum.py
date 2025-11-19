# تعريف عقدة الشجرة
# (هذا الكود يعطيك شكل العقدة المستخدمة في الاختبار)
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def hasPathSum(self, root: Optional[TreeNode], targetSum: int) -> bool:
        
        # لو الشجرة فاضية → لا يوجد مسارات
        if not root:
            return False
        
        # نطرح قيمة العقدة الحالية من الهدف
        targetSum -= root.val
        
        # لو وصلنا لعقدة ورقية (مفيش أبناء)
        if not root.left and not root.right:
            # لو الهدف وصل للصفر → لقيْنَا المسار
            return targetSum == 0
        
        # نبحث في اليسار أو اليمين، لو أي واحد رجّع True → خلاص
        return (self.hasPathSum(root.left, targetSum) or
                self.hasPathSum(root.right, targetSum))
