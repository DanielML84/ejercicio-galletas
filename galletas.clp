;;; Galletas de la abuela Maria - control difuso del horno (FuzzyCLIPS)

;;; Variable de entrada: indice cromatico (0 = cruda, 10 = chamuscada)
(deftemplate indice-cromatico
  0 10
  ((un-poco-crudas (0 1) (4 1) (6 0.5) (7 0))
   (medio-hechas   (3 0) (5 1) (6 1) (8 0))
   (doraditas      (5 0) (7 1) (10 1))))

;;; Variable de salida: temperatura del horno en grados Celsius
(deftemplate temperatura
  150 250 C
  ((baja  (150 0) (160 1) (180 1) (190 0))
   (media (170 0) (190 1) (210 1) (230 0))
   (alta  (210 0) (220 1) (240 1) (250 0))))

;;; Base de conocimientos: las reglas de la abuela
(defrule regla-a
  (indice-cromatico un-poco-crudas)
  =>
  (assert (temperatura media)))

(defrule regla-b
  (indice-cromatico medio-hechas)
  =>
  (assert (temperatura alta)))

(defrule regla-c
  (indice-cromatico doraditas)
  =>
  (assert (temperatura baja)))