from src.utils import segments_intersect


class CrossingCounter:
    """
    Counts how many unique tracked objects cross a user-defined line.
    """
    def __init__(self,p1,p2):
        self.p1=p1
        self.p2=p2
        self.previous_center={}
        self.crossed_id=set()
        self.count=0
    
    def update(self,track_id,center):
        """
        Updates the position of a tracked object.

        Args:
            track_id (int): Unique ID assigned by the tracker.
            center (tuple): Current center (x, y) of the object.

        Returns:
            bool: True if the object crossed the line for the first time,
                otherwise False.
        """
        #ignore object already counted
        if track_id in self.crossed_id:
            self.previous_center[track_id]=center
            return False
        # first time see this object
        if track_id not in self.previous_center:
            self.previous_center[track_id]=center
            return False

        previous_center=self.previous_center[track_id]

        # Check if the movement intersects the counting line.

        if segments_intersect(previous_center,center,self.p1,self.p2):
            self.count+=1
            self.crossed_id.add(track_id)
            # Updating latest position before returning.
            self.previous_center[track_id] = center
            return True
        self.previous_center[track_id] = center
        return False
    
    def get_count(self):
        """return the total crossed object"""
        return self.count
    
    def reset(self):
        """Resets the counter."""
        self.previous_center.clear()
        self.crossed_ids.clear()
        self.count = 0

