from cloudinary_storage.storage import MediaCloudinaryStorage

class RewindingCloudinaryStorage(MediaCloudinaryStorage):
    def _save(self, name, content):
        content.seek(0)
        return super()._save(name, content)