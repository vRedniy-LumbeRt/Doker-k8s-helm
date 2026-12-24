{{- define "notes.name" -}}
{{- .Release.Name | trunc 45 | trimSuffix "-" -}}
{{- end -}}

{{- define "notes.appName" -}}
{{- include "notes.name" . }}-app
{{- end -}}

{{- define "notes.dbName" -}}
{{- include "notes.name" . }}-db
{{- end -}}

{{- define "notes.secretName" -}}
{{- if .Values.postgresql.existingSecret -}}
{{- .Values.postgresql.existingSecret -}}
{{- else -}}
{{- include "notes.name" . }}-postgres-auth
{{- end -}}
{{- end -}}

{{- define "notes.dbHost" -}}
{{- include "notes.dbName" . }}.{{ .Release.Namespace }}.svc.{{ .Values.clusterDomain }}
{{- end -}}

{{- define "notes.postgresImage" -}}
{{- .Values.postgresql.image.repository }}:{{ .Values.postgresql.image.tag }}
{{- end -}}

{{- define "notes.labels" -}}
app.kubernetes.io/name: notes
app.kubernetes.io/instance: {{ .Release.Name | quote }}
app.kubernetes.io/managed-by: {{ .Release.Service | quote }}
helm.sh/chart: {{ .Chart.Name }}-{{ .Chart.Version | replace "+" "_" }}
{{- end -}}

{{- define "notes.selector" -}}
app.kubernetes.io/name: notes
app.kubernetes.io/instance: {{ .Release.Name | quote }}
{{- end -}}
