import threading
import db
import multiprocessing

class SDB:

    
    

    def __init__(self, path):
        self.semaphore = threading.Semaphore(10)
        self.mutex = threading.Lock()
        self.db = db.DB(path)


    def read(self, key):

        with self.semaphore:
            return self.db.read(key)


    def update(self, key, value):
        with self.mutex:

            semaphore_counter = 0
            try:    

                for _ in range(10):
                    self.semaphore.acquire() # unfixable race: an interrupt (e.g. Ctrl+C) right after acquire but before the counter update leaks one slot; acceptable since Ctrl+C only hits the main thread and means shutdown anyway
                    semaphore_counter += 1

                self.db.update(key, value)

            finally:

                for _ in range(semaphore_counter):
                    self.semaphore.release()

    def insert(self, key, value):
        with self.mutex:

            semaphore_counter = 0
            try:    

                for _ in range(10):
                    self.semaphore.acquire() # unfixable race: an interrupt (e.g. Ctrl+C) right after acquire but before the counter update leaks one slot; acceptable since Ctrl+C only hits the main thread and means shutdown anyway
                    semaphore_counter += 1

                self.db.insert(key, value)

            finally:

                for _ in range(semaphore_counter):
                    self.semaphore.release()

    def delete(self, key):
            with self.mutex:
    
                semaphore_counter = 0
                try:    
    
                    for _ in range(10):
                        self.semaphore.acquire() # unfixable race: an interrupt (e.g. Ctrl+C) right after acquire but before the counter update leaks one slot; acceptable since Ctrl+C only hits the main thread and means shutdown anyway
                        semaphore_counter += 1
    
                    self.db.delete(key)
    
                finally:
    
                    for _ in range(semaphore_counter):
                        self.semaphore.release()
        