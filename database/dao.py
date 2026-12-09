from database.DB_connect import DBConnect
from model.magazzino import Magazzino
from model.rotta import Rotta

class DAO:
    """
    Implementare tutte le funzioni necessarie a interrogare il database.
    """

    @staticmethod
    def get_magazzini():
        cnx = DBConnect.get_connection()
        result = []

        if cnx is None:
            print("❌ Errore di connessione al database.")
            return None

        cursor = cnx.cursor(dictionary=True)
        query = """ SELECT id FROM magazzino"""
        try:
            cursor.execute(query)
            rows = cursor.fetchall()
            for row in rows:
                magazzino = Magazzino(
                    id=row["id"],
                )
                result.append(magazzino)
        except Exception as e:
            print(f"Errore durante la query get_magazzini: {e}")
            result = None
        finally:
            cursor.close()
            cnx.close()

        return result

    @staticmethod
    def get_rotte():
        cnx = DBConnect.get_connection()
        result = []

        if cnx is None:
            print("❌ Errore di connessione al database.")
            return None

        cursor = cnx.cursor(dictionary=True)
        query = """ SELECT id, id_magazzino1, id_magazzino2, distanza, tipo_strada, anno FROM rotta"""
        try:
            cursor.execute(query)
            rows = cursor.fetchall()
            for row in rows:
                rotta = Rotta(
                    id=row["id"],
                    id_magazzino1=row["id_magazzino1"],
                    id_magazzino2=row["id_magazzino2"],
                    distanza=row["distanza"],
                    tipo_strada=row["tipo_strada"],
                    anno=row["anno"],
                )
                result.append(rotta)
        except Exception as e:
            print(f"Errore durante la query get_magazzini: {e}")
            result = None
        finally:
            cursor.close()
            cnx.close()

        return result
