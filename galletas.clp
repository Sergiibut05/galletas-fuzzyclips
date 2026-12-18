;;; ===================================================================
;;;  Galletas de la abuela Maria
;;;  Control difuso de un horno con un sistema experto en FuzzyCLIPS
;;;
;;;  Master de FP en Inteligencia Artificial y Big Data
;;;
;;;  Uso (dentro de FuzzyCLIPS):
;;;     (load "galletas.clp")
;;;     (reset)
;;;     (run)
;;; ===================================================================


;;; -------------------------------------------------------------------
;;;  VARIABLES LINGUISTICAS (conjuntos difusos)
;;;  Notacion FuzzyCLIPS: (x mu)  equivale a  mu/x  del enunciado
;;; -------------------------------------------------------------------

;;; Variable de entrada: indice cromatico de las galletas
;;; (0 = galleta cruda ; 10 = galleta chamuscada)
(deftemplate indice
   0 10 puntos
   (
      (poco-crudas  (0 1) (4 1) (6 0.5) (7 0))   ; (1/0, 1/4, 0.5/6, 0/7)
      (medio-hechas (3 0) (5 1) (6 1) (8 0))     ; (0/3, 1/5, 1/6, 0/8)
      (doraditas    (5 0) (7 1) (10 1))          ; (0/5, 1/7, 1/10)
   )
)

;;; Variable de salida: temperatura del horno en grados centigrados
(deftemplate temperatura
   150 250 grados-C
   (
      (baja  (150 0) (160 1) (180 1) (190 0))    ; (0/150, 1/160, 1/180, 0/190)
      (media (170 0) (190 1) (210 1) (230 0))    ; (0/170, 1/190, 1/210, 0/230)
      (alta  (210 0) (220 1) (240 1) (250 0))    ; (0/210, 1/220, 1/240, 0/250)
   )
)


;;; -------------------------------------------------------------------
;;;  BASE DE HECHOS
;;;  Indice cromatico observado = 6, introducido como valor nitido
;;;  (singleton difuso en x = 6).
;;; -------------------------------------------------------------------
(deffacts observacion
   (indice (6 0) (6 1) (6 0))
)


;;; -------------------------------------------------------------------
;;;  BASE DE CONOCIMIENTOS (reglas de la abuela Maria)
;;; -------------------------------------------------------------------

;;; a) Si las galletas estan un poco crudas -> temperatura media
(defrule regla-a
   (indice poco-crudas)
   =>
   (assert (temperatura media))
)

;;; b) Si las galletas estan medio hechas -> temperatura alta
(defrule regla-b
   (indice medio-hechas)
   =>
   (assert (temperatura alta))
)

;;; c) Si las galletas estan doraditas -> temperatura baja
(defrule regla-c
   (indice doraditas)
   =>
   (assert (temperatura baja))
)


;;; -------------------------------------------------------------------
;;;  DIFUSIFICACION: muestra los grados de pertenencia de la entrada
;;; -------------------------------------------------------------------
(defrule mostrar-difusificacion
   (declare (salience 10))
   =>
   (printout t crlf "===== DIFUSIFICACION (indice cromatico = 6) =====" crlf)
   (printout t "  mu poco-crudas (6)  = "
      (get-fs-value (create-fuzzy-value indice poco-crudas) 6) crlf)
   (printout t "  mu medio-hechas (6) = "
      (get-fs-value (create-fuzzy-value indice medio-hechas) 6) crlf)
   (printout t "  mu doraditas (6)    = "
      (get-fs-value (create-fuzzy-value indice doraditas) 6) crlf)
)


;;; -------------------------------------------------------------------
;;;  DESDIFUSIFICACION: se ejecuta al final (salience baja), cuando
;;;  todas las reglas han contribuido al conjunto difuso de salida.
;;; -------------------------------------------------------------------
(defrule desdifusificar
   (declare (salience -10))
   ?t <- (temperatura ?)
   =>
   (printout t crlf "===== CONJUNTO DIFUSO AGREGADO (temperatura) =====" crlf)
   (plot-fuzzy-value t "*" 150 250 ?t)
   (printout t crlf "===== DESDIFUSIFICACION =====" crlf)
   (printout t "  Media de los maximos (MOM) = "
      (maximum-defuzzify ?t) " grados C" crlf)
   (printout t "  Centro de gravedad   (COG) = "
      (moment-defuzzify ?t) " grados C" crlf crlf)
)
