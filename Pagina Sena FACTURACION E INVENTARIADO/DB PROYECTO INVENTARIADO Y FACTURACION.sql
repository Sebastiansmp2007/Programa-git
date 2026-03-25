-- MySQL dump 10.13  Distrib 8.0.44, for Win64 (x86_64)
--
-- Host: 127.0.0.1    Database: base_productos
-- ------------------------------------------------------
-- Server version	9.5.0

/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!50503 SET NAMES utf8 */;
/*!40103 SET @OLD_TIME_ZONE=@@TIME_ZONE */;
/*!40103 SET TIME_ZONE='+00:00' */;
/*!40014 SET @OLD_UNIQUE_CHECKS=@@UNIQUE_CHECKS, UNIQUE_CHECKS=0 */;
/*!40014 SET @OLD_FOREIGN_KEY_CHECKS=@@FOREIGN_KEY_CHECKS, FOREIGN_KEY_CHECKS=0 */;
/*!40101 SET @OLD_SQL_MODE=@@SQL_MODE, SQL_MODE='NO_AUTO_VALUE_ON_ZERO' */;
/*!40111 SET @OLD_SQL_NOTES=@@SQL_NOTES, SQL_NOTES=0 */;
SET @MYSQLDUMP_TEMP_LOG_BIN = @@SESSION.SQL_LOG_BIN;
SET @@SESSION.SQL_LOG_BIN= 0;

--
-- GTID state at the beginning of the backup 
--

SET @@GLOBAL.GTID_PURGED=/*!80000 '+'*/ 'f98ca63a-be9b-11f0-9af9-280c500483a4:1-101';

--
-- Table structure for table `activos corrientes`
--

DROP TABLE IF EXISTS `activos corrientes`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `activos corrientes` (
  `idACTIVOS CORRIENTES` int NOT NULL AUTO_INCREMENT,
  `NOMBRE` varchar(45) DEFAULT NULL,
  `CANTIDAD` varchar(45) DEFAULT NULL,
  `UBICACION` varchar(45) DEFAULT NULL,
  `FECHA DE CADUCIDAD` varchar(45) DEFAULT NULL,
  `NOTAS ADICIONALES` varchar(100) DEFAULT NULL,
  PRIMARY KEY (`idACTIVOS CORRIENTES`)
) ENGINE=InnoDB AUTO_INCREMENT=103 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `activos corrientes`
--

LOCK TABLES `activos corrientes` WRITE;
/*!40000 ALTER TABLE `activos corrientes` DISABLE KEYS */;
INSERT INTO `activos corrientes` VALUES (100,'Harina','10kg','Almacen 1','Verano 2026','Conservar en ambientes secos'),(101,'Huevos','30 Docenas','ALmacen 2','---','---');
/*!40000 ALTER TABLE `activos corrientes` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `detalle_factura`
--

DROP TABLE IF EXISTS `detalle_factura`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `detalle_factura` (
  `id` int NOT NULL AUTO_INCREMENT,
  `id_factura` int DEFAULT NULL,
  `producto` varchar(45) DEFAULT NULL,
  `cantidad` int DEFAULT NULL,
  `valor_unitario` decimal(10,2) DEFAULT NULL,
  `subtotal` decimal(10,2) DEFAULT NULL,
  PRIMARY KEY (`id`),
  KEY `id_factura` (`id_factura`),
  CONSTRAINT `detalle_factura_ibfk_1` FOREIGN KEY (`id_factura`) REFERENCES `facturas` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=9 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `detalle_factura`
--

LOCK TABLES `detalle_factura` WRITE;
/*!40000 ALTER TABLE `detalle_factura` DISABLE KEYS */;
INSERT INTO `detalle_factura` VALUES (1,2,'Patel de chocolate',2,12.00,24.00),(2,3,'Cupcake',3,5.00,15.00),(3,3,'Cupcake',3,5000.00,15000.00),(4,4,'Patel de chocolate',12,12.00,144.00),(5,5,'Patel de chocolate',12,33.00,396.00),(6,5,'Patel de chocolate',12,34.00,408.00),(7,6,'Patel de chocolate',1,900.00,900.00),(8,7,'Patel de chocolate',2,12.00,24.00);
/*!40000 ALTER TABLE `detalle_factura` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `equipo de oficina`
--

DROP TABLE IF EXISTS `equipo de oficina`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `equipo de oficina` (
  `idEQUIPO DE OFICINA` int NOT NULL AUTO_INCREMENT,
  `NOMBRE` varchar(45) DEFAULT NULL,
  `CANTIDAD` varchar(45) DEFAULT NULL,
  `UBICACION` varchar(45) DEFAULT NULL,
  `CARACTERISTICAS` varchar(45) DEFAULT NULL,
  `NOTAS ADICIONALES` varchar(100) DEFAULT NULL,
  PRIMARY KEY (`idEQUIPO DE OFICINA`)
) ENGINE=InnoDB AUTO_INCREMENT=3 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `equipo de oficina`
--

LOCK TABLES `equipo de oficina` WRITE;
/*!40000 ALTER TABLE `equipo de oficina` DISABLE KEYS */;
INSERT INTO `equipo de oficina` VALUES (1,'Computador','2','Oficina central','CPU intel, RAM 16gb','Computadores principales');
/*!40000 ALTER TABLE `equipo de oficina` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `facturas`
--

DROP TABLE IF EXISTS `facturas`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `facturas` (
  `id` int NOT NULL AUTO_INCREMENT,
  `fecha` datetime NOT NULL,
  `usuario` varchar(45) NOT NULL,
  `total` decimal(10,2) NOT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=9 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `facturas`
--

LOCK TABLES `facturas` WRITE;
/*!40000 ALTER TABLE `facturas` DISABLE KEYS */;
INSERT INTO `facturas` VALUES (1,'2026-02-26 00:00:00','usuario 1',20000.00),(2,'2026-02-26 21:23:07','admin',24.00),(3,'2026-02-26 21:38:40','admin',15015.00),(4,'2026-02-27 09:47:10','admin',144.00),(5,'2026-02-27 09:47:42','admin',804.00),(6,'2026-02-27 18:31:05','admin',900.00),(7,'2026-02-27 19:48:07','admin',24.00),(8,'2026-03-23 16:25:12','admin',0.00);
/*!40000 ALTER TABLE `facturas` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `maquinaria`
--

DROP TABLE IF EXISTS `maquinaria`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `maquinaria` (
  `idMAQUINARIA` int NOT NULL AUTO_INCREMENT,
  `NOMBRE` varchar(45) DEFAULT NULL,
  `CANTIDAD` varchar(45) DEFAULT NULL,
  `UBICACION` varchar(45) DEFAULT NULL,
  `CARACTERISTICAS` varchar(45) DEFAULT NULL,
  `NOTAS ADICIONALES` varchar(100) DEFAULT NULL,
  PRIMARY KEY (`idMAQUINARIA`)
) ENGINE=InnoDB AUTO_INCREMENT=3 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `maquinaria`
--

LOCK TABLES `maquinaria` WRITE;
/*!40000 ALTER TABLE `maquinaria` DISABLE KEYS */;
INSERT INTO `maquinaria` VALUES (1,'Batidora','3','Cocina 1','MARCA: HOFFEN','Limpiar antes de guardar');
/*!40000 ALTER TABLE `maquinaria` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `productos disponibles`
--

DROP TABLE IF EXISTS `productos disponibles`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `productos disponibles` (
  `idProductos_disponibles` int NOT NULL AUTO_INCREMENT,
  `Nombre producto` varchar(45) DEFAULT NULL,
  `Tipo` varchar(45) DEFAULT NULL,
  `Cantidad` varchar(45) DEFAULT NULL,
  `Ubicacion` varchar(45) DEFAULT NULL,
  `Valor monetario` varchar(45) DEFAULT NULL,
  `Notas adicionales` varchar(100) DEFAULT NULL,
  PRIMARY KEY (`idProductos_disponibles`)
) ENGINE=InnoDB AUTO_INCREMENT=5 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `productos disponibles`
--

LOCK TABLES `productos disponibles` WRITE;
/*!40000 ALTER TABLE `productos disponibles` DISABLE KEYS */;
INSERT INTO `productos disponibles` VALUES (1,'Patel de chocolate','Pastel','15','Mostrador 1 ','10.000','Patel de chocolate 3 leches y fresas'),(2,'Cupcake','Postre','19','mostrador 2','5.000',NULL),(3,'Postre de maracuya','postre','20','mostrador 1','10.000','');
/*!40000 ALTER TABLE `productos disponibles` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `terrenos`
--

DROP TABLE IF EXISTS `terrenos`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `terrenos` (
  `idTERRENOS` int NOT NULL AUTO_INCREMENT,
  `NOMBRE` varchar(45) DEFAULT NULL,
  `CARACTERISTICAS` varchar(45) DEFAULT NULL,
  `UBICACION` varchar(45) DEFAULT NULL,
  `NOTAS ADICIONALES` varchar(100) DEFAULT NULL,
  PRIMARY KEY (`idTERRENOS`)
) ENGINE=InnoDB AUTO_INCREMENT=3 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `terrenos`
--

LOCK TABLES `terrenos` WRITE;
/*!40000 ALTER TABLE `terrenos` DISABLE KEYS */;
INSERT INTO `terrenos` VALUES (1,'Terreno 1','70mts2','Bogota','---');
/*!40000 ALTER TABLE `terrenos` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `usuarios plataforma`
--

DROP TABLE IF EXISTS `usuarios plataforma`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `usuarios plataforma` (
  `idUSUARIOS PLATAFORMA` int NOT NULL AUTO_INCREMENT,
  `NOMBRE DE USUSARIO PLATAFORMA` varchar(45) DEFAULT NULL,
  `NOMBRE COMPLETO` varchar(45) DEFAULT NULL,
  `CONTRASEÑA PLATAFORMA` varchar(45) DEFAULT NULL,
  `TELEFONO` varchar(45) DEFAULT NULL,
  `CORREO` varchar(45) DEFAULT NULL,
  `PERMISO AREA DE FACTURACION` varchar(45) DEFAULT NULL,
  `PERMISO AREA DE INVENTARIO` varchar(45) DEFAULT NULL,
  `PERMISO OPCIONES DE ADMINISTRADOR` varchar(45) DEFAULT NULL,
  PRIMARY KEY (`idUSUARIOS PLATAFORMA`)
) ENGINE=InnoDB AUTO_INCREMENT=3 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `usuarios plataforma`
--

LOCK TABLES `usuarios plataforma` WRITE;
/*!40000 ALTER TABLE `usuarios plataforma` DISABLE KEYS */;
INSERT INTO `usuarios plataforma` VALUES (1,'Usuario 1','Raul Perez','12345','1111111','raul@gmail','SI','SI','NO'),(2,'Sanchez','Miller Sanchez','1234','11111','ms@gmail.com','SI','SI','SI');
/*!40000 ALTER TABLE `usuarios plataforma` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `utensilios`
--

DROP TABLE IF EXISTS `utensilios`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `utensilios` (
  `idUTENSILIOS` int NOT NULL AUTO_INCREMENT,
  `NOMBRE` varchar(45) DEFAULT NULL,
  `CANTIDAD` varchar(45) DEFAULT NULL,
  `FUNCION` varchar(45) DEFAULT NULL,
  `CARACTERISTICAS` varchar(45) DEFAULT NULL,
  `NOTAS ADICIONALES` varchar(100) DEFAULT NULL,
  PRIMARY KEY (`idUTENSILIOS`)
) ENGINE=InnoDB AUTO_INCREMENT=3 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `utensilios`
--

LOCK TABLES `utensilios` WRITE;
/*!40000 ALTER TABLE `utensilios` DISABLE KEYS */;
INSERT INTO `utensilios` VALUES (1,'Cucharon','20','Multiples funciones','----','---');
/*!40000 ALTER TABLE `utensilios` ENABLE KEYS */;
UNLOCK TABLES;
SET @@SESSION.SQL_LOG_BIN = @MYSQLDUMP_TEMP_LOG_BIN;
/*!40103 SET TIME_ZONE=@OLD_TIME_ZONE */;

/*!40101 SET SQL_MODE=@OLD_SQL_MODE */;
/*!40014 SET FOREIGN_KEY_CHECKS=@OLD_FOREIGN_KEY_CHECKS */;
/*!40014 SET UNIQUE_CHECKS=@OLD_UNIQUE_CHECKS */;
/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
/*!40111 SET SQL_NOTES=@OLD_SQL_NOTES */;

-- Dump completed on 2026-03-24 20:39:24
