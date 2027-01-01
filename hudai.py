#understand the async 


async def get_notes():
    notes = db.note.find()
    return list(notes) 



async def get_notes():
    notes = db.note.find()
    return list(notes) 