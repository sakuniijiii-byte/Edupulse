package cc.edupulse.app;

import android.appwidget.AppWidgetManager;
import android.content.ComponentName;
import android.content.Context;
import android.content.SharedPreferences;
import com.getcapacitor.JSObject;
import com.getcapacitor.Plugin;
import com.getcapacitor.PluginCall;
import com.getcapacitor.PluginMethod;
import com.getcapacitor.annotation.CapacitorPlugin;

/** A one-way snapshot of the in-app 650 Project roadmap; the web app owns edits. */
@CapacitorPlugin(name = "WidgetBridge")
public class WidgetBridge extends Plugin {
  @PluginMethod
  public void setRoadmap(PluginCall call) {
    String title = call.getString("title", "");
    Integer completed = call.getInt("completed", 0);
    Integer readiness = call.getInt("readiness", 0);
    if (title == null || title.length() > 80 || completed == null || readiness == null
        || completed < 0 || completed > 25 || readiness < 0 || readiness > 100) {
      call.reject("Invalid roadmap snapshot");
      return;
    }
    Context c = getContext();
    SharedPreferences p = c.getSharedPreferences(EduPulseRoadmapWidget.PREFS, Context.MODE_PRIVATE);
    p.edit().putString("title", title).putInt("completed", completed)
      .putInt("readiness", readiness).putBoolean("connected", true).apply();
    AppWidgetManager manager = AppWidgetManager.getInstance(c);
    int[] ids = manager.getAppWidgetIds(new ComponentName(c, EduPulseRoadmapWidget.class));
    for (int id : ids) EduPulseRoadmapWidget.update(c, manager, id);
    call.resolve(new JSObject());
  }
}
