class AcceptedElementsTab:
    def __init__(self,frame_locator):
        self.frame=frame_locator
        
    def accept_draggable(self):     #Draggable
        return self.frame.locator("#draggable")   
    
    def deny_draggable(self):   #not draggable
        return self.frame.locator("#draggable2")
    
    def drop_zone(self):
        return self.frame.locator("#droppable")
    
    def drop_zone_text(self):
        return self.frame.locator("#droppable p")
    
    def drag_accepted_item(self):
         accept_draggable().drag_to(self.drop_zone)
        
    def drag_denied_item(self):
        """Drag the denied draggable to the drop zone."""
        self.deny_draggable().drag_to(self.drop_zone())
     
    def get_drop_zone_text(self) -> str:
        return ( self.drop_zone_text().inner_text()).strip()
 
    def is_drop_zone_highlighted(self) -> bool:
        """Check if the drop zone has the 'ui-state-highlight' class after drop."""
        class_attr =  self.drop_zone().get_attribute("class")
        return "ui-state-highlight" in (class_attr or "")                